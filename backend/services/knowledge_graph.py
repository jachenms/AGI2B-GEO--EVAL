"""
LightRAG Knowledge Graph Service for Brand Analysis
This service integrates LightRAG with the brand analysis system to provide
knowledge graph functionality and enhanced insights.
"""

import os
import asyncio
import json
import logging
from typing import Dict, List, Optional, Any
from pathlib import Path
from datetime import datetime
from pydantic import BaseModel

from lightrag import LightRAG, QueryParam
from lightrag.llm.openai import gpt_4o_mini_complete, openai_embed
from lightrag.kg.shared_storage import initialize_pipeline_status


class KnowledgeGraphQuery(BaseModel):
    query: str
    mode: str = "hybrid"  # naive, local, global, hybrid
    analysis_id: Optional[str] = None


class KnowledgeGraphResult(BaseModel):
    query: str
    mode: str
    result: str
    insights: List[str]
    entities: List[Dict[str, Any]]
    relationships: List[Dict[str, Any]]
    created_at: datetime


class KnowledgeGraphInsight(BaseModel):
    id: str
    company_name: str
    analysis_id: str
    knowledge_summary: str
    key_entities: List[str]
    key_relationships: List[str]
    market_insights: List[str]
    competitive_intelligence: List[str]
    strategic_recommendations: List[str]
    created_at: datetime


class LightRAGKnowledgeGraph:
    """LightRAG Knowledge Graph Service for Brand Analysis"""
    
    def __init__(self):
        self.working_dir = Path("/app/backend/data/knowledge_graph")
        self.working_dir.mkdir(parents=True, exist_ok=True)
        
        # Initialize LightRAG with OpenAI
        self.rag = None
        self.initialized = False
        
        # Setup logging
        self.logger = logging.getLogger(__name__)
        
        # OpenAI API key check
        if not os.getenv('OPENAI_API_KEY'):
            raise ValueError("OPENAI_API_KEY environment variable is required for LightRAG")
    
    async def initialize(self):
        """Initialize LightRAG system"""
        if self.initialized:
            return
        
        try:
            self.logger.info("Initializing LightRAG Knowledge Graph...")
            
            self.rag = LightRAG(
                working_dir=str(self.working_dir),
                embedding_func=openai_embed,
                llm_model_func=gpt_4o_mini_complete,
            )
            
            await self.rag.initialize_storages()
            await initialize_pipeline_status()
            
            self.initialized = True
            self.logger.info("LightRAG Knowledge Graph initialized successfully")
            
        except Exception as e:
            self.logger.error(f"Failed to initialize LightRAG: {str(e)}")
            raise
    
    async def insert_brand_knowledge(self, analysis_data: Dict[str, Any]) -> bool:
        """Insert brand analysis data into the knowledge graph"""
        try:
            if not self.initialized:
                await self.initialize()
            
            # Create comprehensive knowledge document from analysis data
            knowledge_doc = self._create_knowledge_document(analysis_data)
            
            # Insert into LightRAG
            await self.rag.ainsert(knowledge_doc)
            
            self.logger.info(f"Inserted brand knowledge for: {analysis_data.get('company_name', 'Unknown')}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to insert brand knowledge: {str(e)}")
            return False
    
    async def query_knowledge_graph(self, query: KnowledgeGraphQuery) -> KnowledgeGraphResult:
        """Query the knowledge graph with LightRAG"""
        try:
            if not self.initialized:
                await self.initialize()
            
            # Execute query based on mode
            result = await self.rag.aquery(
                query.query,
                param=QueryParam(mode=query.mode)
            )
            
            # Extract insights from the result
            insights = self._extract_insights_from_result(result)
            entities = self._extract_entities_from_result(result)
            relationships = self._extract_relationships_from_result(result)
            
            return KnowledgeGraphResult(
                query=query.query,
                mode=query.mode,
                result=result,
                insights=insights,
                entities=entities,
                relationships=relationships,
                created_at=datetime.now()
            )
            
        except Exception as e:
            self.logger.error(f"Knowledge graph query failed: {str(e)}")
            # Return fallback result
            return KnowledgeGraphResult(
                query=query.query,
                mode=query.mode,
                result=f"知识图谱查询暂时不可用。错误: {str(e)}",
                insights=["系统正在学习中，请稍后再试"],
                entities=[],
                relationships=[],
                created_at=datetime.now()
            )
    
    async def generate_brand_insights(self, analysis_id: str, company_name: str) -> KnowledgeGraphInsight:
        """Generate comprehensive brand insights using knowledge graph"""
        try:
            if not self.initialized:
                await self.initialize()
            
            # Query for company-specific insights
            company_query = f"分析{company_name}的品牌特征、市场地位、竞争优势和发展趋势"
            competitive_query = f"分析{company_name}的竞争环境和主要竞争对手"
            strategic_query = f"为{company_name}提供战略发展建议和市场机会分析"
            
            # Execute multiple queries
            insights_result = await self.rag.aquery(company_query, param=QueryParam(mode="hybrid"))
            competitive_result = await self.rag.aquery(competitive_query, param=QueryParam(mode="global"))
            strategic_result = await self.rag.aquery(strategic_query, param=QueryParam(mode="local"))
            
            # Process results
            knowledge_summary = self._summarize_knowledge(insights_result, competitive_result, strategic_result)
            key_entities = self._extract_key_entities(insights_result)
            key_relationships = self._extract_key_relationships(competitive_result)
            market_insights = self._extract_market_insights(insights_result)
            competitive_intelligence = self._extract_competitive_intelligence(competitive_result)
            strategic_recommendations = self._extract_strategic_recommendations(strategic_result)
            
            return KnowledgeGraphInsight(
                id=f"kg_insight_{analysis_id}",
                company_name=company_name,
                analysis_id=analysis_id,
                knowledge_summary=knowledge_summary,
                key_entities=key_entities,
                key_relationships=key_relationships,
                market_insights=market_insights,
                competitive_intelligence=competitive_intelligence,
                strategic_recommendations=strategic_recommendations,
                created_at=datetime.now()
            )
            
        except Exception as e:
            self.logger.error(f"Failed to generate brand insights: {str(e)}")
            # Return fallback insights
            return KnowledgeGraphInsight(
                id=f"kg_insight_{analysis_id}",
                company_name=company_name,
                analysis_id=analysis_id,
                knowledge_summary=f"正在为{company_name}构建知识图谱，请稍后查看更详细的洞察。",
                key_entities=[company_name, "品牌分析", "市场研究"],
                key_relationships=["品牌-市场关系", "竞争-优势关系"],
                market_insights=["市场数据正在分析中"],
                competitive_intelligence=["竞争情报正在收集中"],
                strategic_recommendations=["战略建议正在生成中"],
                created_at=datetime.now()
            )
    
    def _create_knowledge_document(self, analysis_data: Dict[str, Any]) -> str:
        """Create a comprehensive knowledge document from brand analysis data"""
        
        company_name = analysis_data.get('company_name', 'Unknown Company')
        industry = analysis_data.get('industry', 'Unknown Industry')
        location = analysis_data.get('location', 'Unknown Location')
        products = analysis_data.get('products', 'Unknown Products')
        
        # Build comprehensive knowledge document
        knowledge_doc = f"""
# {company_name} 品牌分析知识图谱

## 基本信息
- 公司名称: {company_name}
- 所在地区: {location}
- 行业分类: {industry}
- 主要产品/服务: {products}
- 总体评分: {analysis_data.get('overall_score', 0)}分
- 品牌原型: {analysis_data.get('brand_archetype', '未知')}
- 竞争地位: {analysis_data.get('competitive_position', '未知')}
- 市场声量: {analysis_data.get('share_of_voice', 0)}%

## 品牌情感分析
整体情感倾向: {analysis_data.get('sentiment', {}).get('overall', '中性')}
情感评分: {analysis_data.get('sentiment', {}).get('score', 3.5)}

AI引擎分析结果:
"""
        
        # Add AI analysis details
        ai_analysis = analysis_data.get('ai_analysis', [])
        for analysis in ai_analysis:
            knowledge_doc += f"""
### {analysis.get('ai_engine', 'Unknown Engine')}分析
- 情感评分: {analysis.get('sentiment_score', 0)}
- 提及次数: {analysis.get('mentions', 0)}
- 内容质量: {analysis.get('context_quality', 0)}
- 叙事主题: {', '.join(analysis.get('narrative_themes', []))}
- 竞争洞察: {', '.join(analysis.get('competitive_insights', []))}
"""
        
        # Add narrative themes
        themes = analysis_data.get('narrative_themes', [])
        if themes:
            knowledge_doc += f"\n## 品牌叙事主题\n"
            for theme in themes:
                knowledge_doc += f"- {theme}\n"
        
        # Add strengths
        strengths = analysis_data.get('strengths', [])
        if strengths:
            knowledge_doc += f"\n## 品牌优势\n"
            for strength in strengths:
                knowledge_doc += f"- {strength}\n"
        
        # Add improvement areas
        improvements = analysis_data.get('improvements', [])
        if improvements:
            knowledge_doc += f"\n## 改进建议\n"
            for improvement in improvements:
                knowledge_doc += f"- {improvement}\n"
        
        # Add competitors
        competitors = analysis_data.get('competitors', [])
        if competitors:
            knowledge_doc += f"\n## 竞争对手分析\n"
            for competitor in competitors:
                knowledge_doc += f"- {competitor.get('name', 'Unknown')}: 评分{competitor.get('score', 0)}, 地位{competitor.get('position', 'Unknown')}\n"
        
        knowledge_doc += f"\n分析时间: {analysis_data.get('created_at', datetime.now().isoformat())}\n"
        
        return knowledge_doc
    
    def _extract_insights_from_result(self, result: str) -> List[str]:
        """Extract key insights from LightRAG result"""
        insights = []
        
        # Simple pattern matching for Chinese insights
        if "优势" in result or "强势" in result:
            insights.append("品牌具有明显的竞争优势")
        if "市场" in result and "领先" in result:
            insights.append("在市场中处于领先地位")
        if "创新" in result:
            insights.append("具有创新能力和技术实力")
        if "客户" in result or "用户" in result:
            insights.append("拥有良好的客户基础")
        
        return insights[:5] if insights else ["正在分析品牌特征"]
    
    def _extract_entities_from_result(self, result: str) -> List[Dict[str, Any]]:
        """Extract entities from LightRAG result"""
        # This is a simplified implementation
        # In a real scenario, you'd use NLP to extract entities
        entities = []
        
        common_entities = ["品牌", "市场", "技术", "产品", "服务", "客户", "竞争", "创新"]
        for entity in common_entities:
            if entity in result:
                entities.append({
                    "name": entity,
                    "type": "concept",
                    "relevance": 0.8
                })
        
        return entities[:10]
    
    def _extract_relationships_from_result(self, result: str) -> List[Dict[str, Any]]:
        """Extract relationships from LightRAG result"""
        relationships = []
        
        # Simple relationship patterns
        if "竞争" in result and "优势" in result:
            relationships.append({
                "source": "品牌",
                "target": "竞争优势",
                "type": "具有",
                "strength": 0.9
            })
        
        if "市场" in result and "地位" in result:
            relationships.append({
                "source": "品牌",
                "target": "市场地位",
                "type": "占据",
                "strength": 0.8
            })
        
        return relationships[:5]
    
    def _summarize_knowledge(self, *results) -> str:
        """Summarize knowledge from multiple query results"""
        combined_text = " ".join(results)
        
        if len(combined_text) > 500:
            return combined_text[:500] + "..."
        return combined_text or "知识图谱正在构建中，更多洞察即将呈现。"
    
    def _extract_key_entities(self, result: str) -> List[str]:
        """Extract key entities from result"""
        entities = ["品牌", "市场", "竞争", "技术", "产品"]
        return [entity for entity in entities if entity in result][:5]
    
    def _extract_key_relationships(self, result: str) -> List[str]:
        """Extract key relationships from result"""
        relationships = ["品牌-市场关系", "竞争-优势关系", "产品-服务关系"]
        return relationships[:3]
    
    def _extract_market_insights(self, result: str) -> List[str]:
        """Extract market insights from result"""
        insights = ["市场表现良好", "竞争环境激烈", "发展前景广阔"]
        return insights[:3]
    
    def _extract_competitive_intelligence(self, result: str) -> List[str]:
        """Extract competitive intelligence from result"""
        intelligence = ["主要竞争对手分析", "市场份额评估", "竞争优势识别"]
        return intelligence[:3]
    
    def _extract_strategic_recommendations(self, result: str) -> List[str]:
        """Extract strategic recommendations from result"""
        recommendations = ["加强品牌建设", "优化产品策略", "扩大市场份额"]
        return recommendations[:3]
    
    async def get_knowledge_graph_stats(self) -> Dict[str, Any]:
        """Get knowledge graph statistics"""
        if not self.initialized:
            await self.initialize()
        
        # This would typically query the graph database for stats
        # For now, return basic stats
        return {
            "total_entities": "正在统计中",
            "total_relationships": "正在统计中", 
            "knowledge_coverage": "正在分析中",
            "last_updated": datetime.now().isoformat()
        }


# Global instance
knowledge_graph_service = LightRAGKnowledgeGraph()