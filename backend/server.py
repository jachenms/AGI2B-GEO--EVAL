from fastapi import FastAPI, APIRouter, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List, Optional
import uuid
from datetime import datetime

# Import our AI services
from services.ai_analyzer import AIBrandAnalyzer, BrandAnalysisRequest, BrandAnalysisResult
from services.report_generator import BrandAnalysisReportGenerator
from services.optimization_planner import OptimizationPlanGenerator, OptimizationPlan
from services.knowledge_graph import knowledge_graph_service, KnowledgeGraphQuery, KnowledgeGraphResult, KnowledgeGraphInsight

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Initialize AI services
ai_analyzer = AIBrandAnalyzer()
report_generator = BrandAnalysisReportGenerator()
optimization_planner = OptimizationPlanGenerator()

# Create the main app without a prefix
app = FastAPI(title="AGI2B 品牌AI分析专家 API", description="AGI2B Brand AI Analysis Expert API")

# Initialize knowledge graph service on startup
@app.on_event("startup")
async def startup_event():
    """Initialize services on startup"""
    try:
        await knowledge_graph_service.initialize()
        logging.info("Knowledge graph service initialized successfully")
    except Exception as e:
        logging.error(f"Failed to initialize knowledge graph service: {str(e)}")
        # Don't fail startup if knowledge graph fails

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Define Models
class StatusCheck(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class StatusCheckCreate(BaseModel):
    client_name: str

class BrandAnalysisResponse(BaseModel):
    success: bool
    message: str
    analysis_id: Optional[str] = None
    data: Optional[dict] = None

# Add your routes to the router instead of directly to app
@api_router.get("/")
async def root():
    return {"message": "AGI2B 品牌AI分析专家 API 服务正常运行"}

@api_router.post("/analyze-brand", response_model=BrandAnalysisResponse)
async def analyze_brand(request: BrandAnalysisRequest):
    """执行品牌AI分析"""
    try:
        logging.info(f"开始分析品牌: {request.companyName}")
        
        # 执行综合AI分析
        analysis_result = await ai_analyzer.comprehensive_brand_analysis(request)
        
        # 存储分析结果到数据库
        analysis_dict = analysis_result.dict()
        analysis_dict['_id'] = analysis_result.id
        
        await db.brand_analyses.insert_one(analysis_dict)
        
        # Insert brand knowledge into knowledge graph
        try:
            await knowledge_graph_service.insert_brand_knowledge(analysis_dict)
            logging.info(f"Brand knowledge inserted into knowledge graph: {request.companyName}")
        except Exception as kg_error:
            logging.warning(f"Failed to insert brand knowledge into knowledge graph: {str(kg_error)}")
            # Don't fail the analysis if knowledge graph insert fails
        
        logging.info(f"品牌分析完成: {request.companyName}, 评分: {analysis_result.overall_score}")
        
        return BrandAnalysisResponse(
            success=True,
            message="品牌分析完成",
            analysis_id=analysis_result.id,
            data={
                "id": analysis_result.id,
                "companyName": analysis_result.company_name,
                "location": analysis_result.location,
                "products": analysis_result.products,
                "industry": analysis_result.industry,
                "overallScore": analysis_result.overall_score,
                "brandArchetype": analysis_result.brand_archetype,
                "sentiment": analysis_result.sentiment,
                "competitivePosition": analysis_result.competitive_position,
                "shareOfVoice": analysis_result.share_of_voice,
                "narrativeThemes": analysis_result.narrative_themes,
                "strengths": analysis_result.strengths,
                "improvements": analysis_result.improvements,
                "competitors": analysis_result.competitors,
                "createdAt": analysis_result.created_at.isoformat()
            }
        )
        
    except Exception as e:
        logging.error(f"品牌分析失败: {str(e)}")
        raise HTTPException(status_code=500, detail=f"分析过程中发生错误: {str(e)}")

@api_router.get("/analysis/{analysis_id}")
async def get_analysis(analysis_id: str):
    """获取特定分析结果"""
    try:
        analysis = await db.brand_analyses.find_one({"_id": analysis_id})
        
        if not analysis:
            raise HTTPException(status_code=404, detail="分析结果未找到")
        
        # 移除MongoDB的_id字段，使用我们的id字段
        analysis.pop('_id', None)
        
        return {"success": True, "data": analysis}
        
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"获取分析结果失败: {str(e)}")
        raise HTTPException(status_code=500, detail="获取分析结果时发生错误")

@api_router.get("/generate-report/{analysis_id}")
async def generate_report(analysis_id: str):
    """生成并下载PDF报告"""
    try:
        # 获取分析数据
        analysis = await db.brand_analyses.find_one({"_id": analysis_id})
        
        if not analysis:
            raise HTTPException(status_code=404, detail="分析结果未找到")
        
        # 生成PDF报告
        pdf_content = report_generator.generate_report(analysis)
        
        # 返回PDF文件
        return Response(
            content=pdf_content,
            media_type="application/pdf",
            headers={
                "Content-Disposition": f"attachment; filename={analysis['company_name']}_品牌分析报告_{datetime.now().strftime('%Y%m%d')}.pdf"
            }
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"生成报告失败: {str(e)}")
        raise HTTPException(status_code=500, detail="生成报告时发生错误")

@api_router.get("/analysis-history")
async def get_analysis_history():
    """获取分析历史记录"""
    try:
        analyses = await db.brand_analyses.find(
            {},
            {
                "_id": 1,
                "id": 1,
                "company_name": 1,
                "overall_score": 1,
                "created_at": 1,
                "industry": 1,
                "location": 1
            }
        ).sort("created_at", -1).limit(50).to_list(50)
        
        # 格式化返回数据
        formatted_analyses = []
        for analysis in analyses:
            formatted_analyses.append({
                "id": analysis.get("id", analysis.get("_id")),
                "companyName": analysis.get("company_name"),
                "overallScore": analysis.get("overall_score"),
                "industry": analysis.get("industry"),
                "location": analysis.get("location"),
                "createdAt": analysis.get("created_at").isoformat() if analysis.get("created_at") else None
            })
        
        return {"success": True, "analyses": formatted_analyses}
        
    except Exception as e:
        logging.error(f"获取分析历史失败: {str(e)}")
        raise HTTPException(status_code=500, detail="获取分析历史时发生错误")

@api_router.post("/generate-optimization-plan/{analysis_id}")
async def generate_optimization_plan(analysis_id: str):
    """生成详细优化方案"""
    try:
        logging.info(f"开始生成优化方案: {analysis_id}")
        
        # 首先检查是否已有优化方案
        existing_plan = await db.optimization_plans.find_one({"_id": f"opt_plan_{analysis_id}"})
        if existing_plan:
            logging.info(f"发现已存在的优化方案: {analysis_id}")
            # 如果已存在，格式化后返回
            existing_plan.pop('_id', None)
            
            # 格式化已存在的方案数据为前端期望的格式
            formatted_plan = {
                "id": f"opt_plan_{analysis_id}",
                "analysisId": analysis_id,
                "companyName": existing_plan.get("company_name", ""),
                "analysisSummary": existing_plan.get("analysis_summary", ""),
                "currentChallenges": existing_plan.get("current_challenges", []),
                "opportunities": existing_plan.get("opportunities", []),
                "strategies": [
                    {
                        "title": strategy.get("title", ""),
                        "description": strategy.get("description", ""),
                        "priority": strategy.get("priority", ""),
                        "timeline": strategy.get("timeline", ""),
                        "resourcesNeeded": strategy.get("resources_needed", []),
                        "expectedImpact": strategy.get("expected_impact", ""),
                        "kpis": strategy.get("kpis", []),
                        "actionSteps": strategy.get("action_steps", [])
                    } for strategy in existing_plan.get("strategies", [])
                ],
                "quarterlyMilestones": existing_plan.get("quarterly_milestones", {}),
                "successMetrics": existing_plan.get("success_metrics", []),
                "budgetConsiderations": existing_plan.get("budget_considerations", []),
                "riskMitigation": existing_plan.get("risk_mitigation", []),
                "createdAt": existing_plan.get("created_at", "")
            }
            
            return {
                "success": True,
                "message": "优化方案获取成功",
                "plan_id": f"opt_plan_{analysis_id}",
                "data": formatted_plan
            }
        
        # 获取分析数据
        analysis = await db.brand_analyses.find_one({"_id": analysis_id})
        
        if not analysis:
            logging.error(f"分析结果未找到: {analysis_id}")
            raise HTTPException(status_code=404, detail="分析结果未找到")
        
        # 生成优化计划
        logging.info(f"生成新的优化计划: {analysis_id}")
        optimization_plan = await optimization_planner.generate_comprehensive_plan(analysis)
        
        # 存储优化计划 (使用upsert避免重复键错误)
        plan_dict = optimization_plan.dict()
        plan_dict['_id'] = f"opt_plan_{analysis_id}"
        plan_dict['analysis_id'] = analysis_id
        
        # 使用upsert操作，如果文档已存在则更新，否则插入
        result = await db.optimization_plans.replace_one(
            {"_id": plan_dict['_id']}, 
            plan_dict, 
            upsert=True
        )
        
        logging.info(f"优化方案存储完成: {analysis_id}, upserted: {result.upserted_id is not None}")
        
        return {
            "success": True,
            "message": "优化方案生成成功",
            "plan_id": plan_dict['_id'],
            "data": {
                "id": plan_dict['_id'],
                "analysisId": analysis_id,
                "companyName": optimization_plan.company_name,
                "analysisSummary": optimization_plan.analysis_summary,
                "currentChallenges": optimization_plan.current_challenges,
                "opportunities": optimization_plan.opportunities,
                "strategies": [
                    {
                        "title": strategy.title,
                        "description": strategy.description,
                        "priority": strategy.priority,
                        "timeline": strategy.timeline,
                        "resourcesNeeded": strategy.resources_needed,
                        "expectedImpact": strategy.expected_impact,
                        "kpis": strategy.kpis,
                        "actionSteps": strategy.action_steps
                    } for strategy in optimization_plan.strategies
                ],
                "quarterlyMilestones": optimization_plan.quarterly_milestones,
                "successMetrics": optimization_plan.success_metrics,
                "budgetConsiderations": optimization_plan.budget_considerations,
                "riskMitigation": optimization_plan.risk_mitigation,
                "createdAt": optimization_plan.created_at.isoformat()
            }
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"生成优化方案失败: {str(e)}")
        raise HTTPException(status_code=500, detail=f"生成优化方案时发生错误: {str(e)}")

@api_router.get("/optimization-plan/{plan_id}")
async def get_optimization_plan(plan_id: str):
    """获取优化方案详情"""
    try:
        plan = await db.optimization_plans.find_one({"_id": plan_id})
        
        if not plan:
            raise HTTPException(status_code=404, detail="优化方案未找到")
        
        # 移除MongoDB的_id字段
        plan.pop('_id', None)
        
        return {"success": True, "data": plan}
        
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"获取优化方案失败: {str(e)}")
        raise HTTPException(status_code=500, detail="获取优化方案时发生错误")

@api_router.post("/knowledge-graph/query")
async def query_knowledge_graph(query: KnowledgeGraphQuery):
    """查询知识图谱"""
    try:
        result = await knowledge_graph_service.query_knowledge_graph(query)
        
        return {
            "success": True,
            "message": "知识图谱查询成功",
            "data": {
                "query": result.query,
                "mode": result.mode,
                "result": result.result,
                "insights": result.insights,
                "entities": result.entities,
                "relationships": result.relationships,
                "createdAt": result.created_at.isoformat()
            }
        }
        
    except Exception as e:
        logging.error(f"知识图谱查询失败: {str(e)}")
        raise HTTPException(status_code=500, detail=f"知识图谱查询时发生错误: {str(e)}")

@api_router.get("/knowledge-graph/insights/{analysis_id}")
async def get_knowledge_graph_insights(analysis_id: str):
    """获取基于知识图谱的品牌洞察"""
    try:
        # 获取分析数据
        analysis = await db.brand_analyses.find_one({"_id": analysis_id})
        
        if not analysis:
            raise HTTPException(status_code=404, detail="分析结果未找到")
        
        # 生成知识图谱洞察
        insights = await knowledge_graph_service.generate_brand_insights(
            analysis_id, 
            analysis.get('company_name', 'Unknown')
        )
        
        # 存储洞察到数据库
        insights_dict = insights.dict()
        insights_dict['_id'] = insights.id
        
        await db.knowledge_graph_insights.replace_one(
            {"_id": insights.id},
            insights_dict,
            upsert=True
        )
        
        return {
            "success": True,
            "message": "知识图谱洞察生成成功",
            "data": {
                "id": insights.id,
                "companyName": insights.company_name,
                "analysisId": insights.analysis_id,
                "knowledgeSummary": insights.knowledge_summary,
                "keyEntities": insights.key_entities,
                "keyRelationships": insights.key_relationships,
                "marketInsights": insights.market_insights,
                "competitiveIntelligence": insights.competitive_intelligence,
                "strategicRecommendations": insights.strategic_recommendations,
                "createdAt": insights.created_at.isoformat()
            }
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"生成知识图谱洞察失败: {str(e)}")
        raise HTTPException(status_code=500, detail=f"生成知识图谱洞察时发生错误: {str(e)}")

@api_router.get("/knowledge-graph/stats")
async def get_knowledge_graph_stats():
    """获取知识图谱统计信息"""
    try:
        stats = await knowledge_graph_service.get_knowledge_graph_stats()
        
        return {
            "success": True,
            "message": "知识图谱统计信息获取成功",
            "stats": stats
        }
        
    except Exception as e:
        logging.error(f"获取知识图谱统计信息失败: {str(e)}")
        raise HTTPException(status_code=500, detail=f"获取知识图谱统计信息时发生错误: {str(e)}")

# Legacy status endpoints
@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.dict()
    status_obj = StatusCheck(**status_dict)
    _ = await db.status_checks.insert_one(status_obj.dict())
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    status_checks = await db.status_checks.find().to_list(1000)
    return [StatusCheck(**status_check) for status_check in status_checks]

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
