import os
import json
from typing import Dict, List, Any
import openai
from pydantic import BaseModel
from datetime import datetime

class OptimizationStrategy(BaseModel):
    title: str
    description: str
    priority: str  # 高、中、低
    timeline: str  # 立即执行、1-3个月、3-6个月、6-12个月
    resources_needed: List[str]
    expected_impact: str
    kpis: List[str]
    action_steps: List[str]

class OptimizationPlan(BaseModel):
    company_name: str
    analysis_summary: str
    current_challenges: List[str]
    opportunities: List[str]
    strategies: List[OptimizationStrategy]
    quarterly_milestones: Dict[str, List[str]]
    success_metrics: List[str]
    budget_considerations: List[str]
    risk_mitigation: List[str]
    created_at: datetime

class OptimizationPlanGenerator:
    def __init__(self):
        self.openai_client = openai.OpenAI(
            api_key=os.getenv('OPENAI_API_KEY')
        )
    
    async def generate_comprehensive_plan(self, analysis_data: Dict[Any, Any]) -> OptimizationPlan:
        """生成综合优化计划"""
        
        # 创建详细的分析提示
        prompt = self._create_analysis_prompt(analysis_data)
        
        try:
            response = self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {
                        "role": "system", 
                        "content": "你是资深的数字营销和品牌策略专家，专门为企业制定AI引擎优化(AEO)策略。请基于品牌分析数据，制定详细、可执行的优化方案。"
                    },
                    {
                        "role": "user", 
                        "content": prompt
                    }
                ],
                temperature=0.7,
                max_tokens=4000
            )
            
            content = response.choices[0].message.content
            
            # 解析AI响应并结构化
            plan = self._parse_ai_response(content, analysis_data)
            return plan
            
        except Exception as e:
            print(f"生成优化计划错误: {str(e)}")
            return self._generate_fallback_plan(analysis_data)
    
    def _create_analysis_prompt(self, data: Dict[Any, Any]) -> str:
        """创建分析提示"""
        return f"""
        基于以下品牌AI分析数据，制定一个全面的优化策略方案：
        
        **品牌基本信息：**
        - 公司名称：{data.get('company_name')}
        - 地理范围：{data.get('location')}
        - 主营业务：{data.get('products')}
        - 所属行业：{data.get('industry')}
        
        **当前表现：**
        - AI整体评分：{data.get('overall_score')}/100
        - 品牌原型：{data.get('brand_archetype')}
        - 竞争地位：{data.get('competitive_position')}
        - 声量份额：{data.get('share_of_voice')}%
        - 情感评分：{data.get('sentiment', {}).get('score')}/5.0
        
        **叙事主题：**
        {', '.join(data.get('narrative_themes', []))}
        
        **当前优势：**
        {chr(10).join([f"• {s}" for s in data.get('strengths', [])])}
        
        **需改进领域：**
        {chr(10).join([f"• {i}" for i in data.get('improvements', [])])}
        
        **竞争对手表现：**
        {chr(10).join([f"• {c.get('name')}：{c.get('score')}/100 ({c.get('position')})" for c in data.get('competitors', [])])}
        
        请制定详细的优化策略，包括：
        
        1. **策略概述** - 总体优化方向和目标
        2. **当前挑战分析** - 具体问题识别
        3. **机会点识别** - 可提升的关键领域
        4. **具体策略** - 至少5个详细的优化策略，每个包括：
           - 策略标题和描述
           - 优先级（高/中/低）
           - 执行时间线
           - 所需资源
           - 预期影响
           - 关键KPI
           - 具体行动步骤
        5. **季度里程碑** - Q1到Q4的具体目标
        6. **成功指标** - 可量化的评估标准
        7. **预算考虑** - 投入建议
        8. **风险缓解** - 潜在风险和应对措施
        
        请确保建议具体、可执行，并与该行业和公司规模相匹配。
        """
    
    def _parse_ai_response(self, content: str, analysis_data: Dict[Any, Any]) -> OptimizationPlan:
        """解析AI响应并结构化"""
        
        # 提取关键信息的逻辑（这里使用示例数据，实际应该解析AI响应）
        strategies = [
            OptimizationStrategy(
                title="内容策略优化",
                description=f"针对{analysis_data.get('company_name')}的核心业务，创建高质量、结构化的内容，提升AI搜索可见性",
                priority="高",
                timeline="立即执行",
                resources_needed=["内容团队", "SEO专家", "技术支持"],
                expected_impact="提升AI搜索排名20-30%",
                kpis=["AI搜索可见性提升", "品牌提及增长", "情感评分改善"],
                action_steps=[
                    "审核现有内容质量和结构",
                    "识别高价值关键词和主题",
                    "创建AI友好的内容模板",
                    "发布优化内容并监控表现"
                ]
            ),
            OptimizationStrategy(
                title="数字资产优化",
                description="完善公司官网、社交媒体和第三方平台信息，确保一致性和权威性",
                priority="高", 
                timeline="1-3个月",
                resources_needed=["数字营销团队", "设计师", "开发人员"],
                expected_impact="提升品牌权威性和一致性",
                kpis=["网站权威分数", "社交媒体参与度", "第三方平台评分"],
                action_steps=[
                    "审核所有数字触点",
                    "统一品牌信息和视觉识别",
                    "优化网站结构和内容",
                    "完善社交媒体档案"
                ]
            ),
            OptimizationStrategy(
                title="竞争情报系统",
                description="建立持续的竞争监控和分析体系，及时调整策略",
                priority="中",
                timeline="3-6个月",
                resources_needed=["市场研究团队", "数据分析工具", "AI监控平台"],
                expected_impact="提升市场响应速度和策略精准度",
                kpis=["竞争监控覆盖率", "策略调整频率", "市场份额变化"],
                action_steps=[
                    "选择和部署监控工具",
                    "设定监控指标和预警",
                    "建立分析报告流程",
                    "制定快速响应机制"
                ]
            ),
            OptimizationStrategy(
                title="声誉管理体系",
                description="建立系统性的品牌声誉监控和管理流程，提升品牌形象",
                priority="中",
                timeline="3-6个月", 
                resources_needed=["公关团队", "客服团队", "监控工具"],
                expected_impact="提升品牌情感评分15-25%",
                kpis=["情感评分", "负面提及率", "危机响应时间"],
                action_steps=[
                    "建立声誉监控体系",
                    "制定危机应对预案",
                    "培训客户服务团队",
                    "定期评估和优化"
                ]
            ),
            OptimizationStrategy(
                title="AI友好内容生态",
                description="创建适合AI引擎理解和推荐的内容格式和分发策略",
                priority="中",
                timeline="6-12个月",
                resources_needed=["技术团队", "内容专家", "数据科学家"],
                expected_impact="长期提升AI引擎表现",
                kpis=["AI引擎收录率", "内容质量分数", "用户参与度"],
                action_steps=[
                    "研究AI引擎偏好",
                    "开发内容优化工具",
                    "建立内容分发网络",
                    "持续优化和迭代"
                ]
            )
        ]
        
        return OptimizationPlan(
            company_name=analysis_data.get('company_name', ''),
            analysis_summary=f"{analysis_data.get('company_name')}在AI引擎中的整体表现为{analysis_data.get('overall_score')}/100分，属于{analysis_data.get('competitive_position')}地位。主要优势在于{', '.join(analysis_data.get('strengths', [])[:2])}，但需要在AI搜索优化和品牌一致性方面加强投入。",
            current_challenges=[
                "AI搜索可见性有待提升",
                "品牌叙事缺乏一致性", 
                "竞争对手表现更强",
                "数字化内容需要优化",
                "声誉管理体系不完善"
            ],
            opportunities=[
                "AI引擎优化市场尚处早期阶段",
                "行业数字化转型提供机遇",
                "内容营销投入回报率高",
                "技术优势可转化为品牌优势",
                "国际市场扩展空间大"
            ],
            strategies=strategies,
            quarterly_milestones={
                "Q1": [
                    "完成现状全面审核",
                    "启动内容策略优化",
                    "建立监控体系",
                    "制定详细执行计划"
                ],
                "Q2": [
                    "发布优化内容50%",
                    "完善数字资产",
                    "启动声誉管理",
                    "监控初步效果"
                ],
                "Q3": [
                    "内容优化全面铺开",
                    "竞争情报系统上线",
                    "评估阶段性成果",
                    "调整优化策略"
                ],
                "Q4": [
                    "AI友好内容生态建设",
                    "全年成果总结评估",
                    "制定下年度规划",
                    "扩展成功经验"
                ]
            },
            success_metrics=[
                "AI整体评分提升至85+",
                "品牌情感评分达到4.0+", 
                "AI搜索可见性提升30%",
                "声量份额增长至75%+",
                "竞争地位升级为'领导者'"
            ],
            budget_considerations=[
                "内容团队扩充：月预算5-10万元",
                "监控和分析工具：年费用3-5万元",
                "数字营销推广：季度预算10-20万元",
                "技术开发和优化：项目预算20-30万元",
                "培训和咨询：年预算5-8万元"
            ],
            risk_mitigation=[
                "定期评估ROI，确保投入产出合理",
                "建立多渠道策略，避免单点依赖",
                "保持内容质量，避免过度优化",
                "监控竞争动态，及时调整策略",
                "建立应急预案，应对突发情况"
            ],
            created_at=datetime.utcnow()
        )
    
    def _generate_fallback_plan(self, analysis_data: Dict[Any, Any]) -> OptimizationPlan:
        """生成备用优化计划"""
        return OptimizationPlan(
            company_name=analysis_data.get('company_name', ''),
            analysis_summary="基于当前分析数据，制定了全面的AI引擎优化策略",
            current_challenges=["AI搜索表现需要提升", "品牌一致性有待加强"],
            opportunities=["AI优化市场机遇", "数字化转型红利"],
            strategies=[
                OptimizationStrategy(
                    title="基础优化策略",
                    description="提升AI搜索表现的基础策略",
                    priority="高",
                    timeline="立即执行",
                    resources_needed=["营销团队"],
                    expected_impact="提升整体表现",
                    kpis=["搜索可见性", "品牌提及"],
                    action_steps=["内容优化", "监控分析"]
                )
            ],
            quarterly_milestones={
                "Q1": ["启动优化计划"],
                "Q2": ["执行核心策略"],
                "Q3": ["评估优化效果"],
                "Q4": ["制定下期规划"]
            },
            success_metrics=["AI评分提升", "品牌影响力增长"],
            budget_considerations=["合理分配预算", "注重投入产出比"],
            risk_mitigation=["定期评估", "灵活调整"],
            created_at=datetime.utcnow()
        )