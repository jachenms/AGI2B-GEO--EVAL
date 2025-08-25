import re
import json
from typing import Dict, List, Any, Optional, TYPE_CHECKING
from .company_research import CompanyIntelligence

if TYPE_CHECKING:
    from .ai_analyzer import BrandAnalysisRequest, AIAnalysisResult

class IntelligentBrandScorer:
    def __init__(self):
        # 行业基准分数
        self.industry_baselines = {
            "科技互联网": 75,
            "制造业": 65, 
            "金融服务": 70,
            "零售电商": 68,
            "教育培训": 62,
            "医疗健康": 67,
            "房地产": 60,
            "汽车": 72,
            "餐饮服务": 55,
            "旅游酒店": 58,
            "能源": 63,
            "其他": 60
        }
        
        # 公司规模评估关键词
        self.scale_keywords = {
            "大型": ["全球", "世界", "国际", "领先", "巨头", "龙头", "第一", "最大", "top", "全球化"],
            "中型": ["全国", "国内", "主要", "知名", "著名", "重要"],
            "小型": ["本地", "地区", "小型", "初创", "新兴"]
        }
        
        # 品牌影响力关键词
        self.influence_keywords = {
            "高": ["领导者", "领先", "第一", "龙头", "巨头", "知名", "著名", "顶级", "优秀", "卓越"],
            "中": ["主要", "重要", "有影响", "知名度", "市场地位"],
            "低": ["新兴", "成长", "发展", "小众", "利基"]
        }
        
        # 技术能力关键词
        self.tech_keywords = {
            "AI": 15, "人工智能": 15, "机器学习": 12, "深度学习": 12,
            "大数据": 10, "云计算": 12, "区块链": 10, "物联网": 8,
            "5G": 10, "自动驾驶": 15, "智能": 8, "数字化": 6
        }

    def calculate_company_score(self, 
                              request: BrandAnalysisRequest,
                              company_intel: Optional[CompanyIntelligence],
                              ai_results: List[AIAnalysisResult]) -> Dict[str, Any]:
        """基于公司具体信息计算智能评分"""
        
        print(f"开始智能评分: {request.companyName}")
        
        # 1. 获取行业基准分
        base_score = self.industry_baselines.get(request.industry, 60)
        print(f"行业基准分: {base_score}")
        
        # 2. 基于公司规模调整 (+/-15分)
        scale_adjustment = self._calculate_scale_score(request, company_intel)
        print(f"规模调整分: {scale_adjustment}")
        
        # 3. 基于品牌影响力调整 (+/-10分)
        influence_adjustment = self._calculate_influence_score(request, company_intel)
        print(f"影响力调整分: {influence_adjustment}")
        
        # 4. 基于技术能力调整 (+/-8分)
        tech_adjustment = self._calculate_tech_score(request, company_intel)
        print(f"技术能力调整分: {tech_adjustment}")
        
        # 5. 基于市场地位调整 (+/-7分)
        market_adjustment = self._calculate_market_position_score(company_intel)
        print(f"市场地位调整分: {market_adjustment}")
        
        # 6. 基于AI分析结果调整 (+/-10分)
        ai_adjustment = self._calculate_ai_analysis_score(ai_results)
        print(f"AI分析调整分: {ai_adjustment}")
        
        # 7. 基于财务状况调整 (+/-5分)
        financial_adjustment = self._calculate_financial_score(company_intel)
        print(f"财务状况调整分: {financial_adjustment}")
        
        # 计算最终分数
        final_score = base_score + scale_adjustment + influence_adjustment + tech_adjustment + market_adjustment + ai_adjustment + financial_adjustment
        
        # 确保分数在合理范围内 (30-95)
        final_score = max(30, min(95, final_score))
        
        # 计算各维度评分
        sentiment_score = self._calculate_sentiment_score(ai_results, final_score)
        share_of_voice = self._calculate_share_of_voice(final_score, scale_adjustment)
        
        return {
            "overall_score": int(final_score),
            "sentiment_score": sentiment_score,
            "share_of_voice": share_of_voice,
            "score_breakdown": {
                "industry_baseline": base_score,
                "scale_adjustment": scale_adjustment,
                "influence_adjustment": influence_adjustment,
                "tech_adjustment": tech_adjustment,
                "market_adjustment": market_adjustment,
                "ai_adjustment": ai_adjustment,
                "financial_adjustment": financial_adjustment
            }
        }
    
    def _calculate_scale_score(self, request: BrandAnalysisRequest, company_intel: Optional[CompanyIntelligence]) -> int:
        """计算公司规模评分调整"""
        scale_score = 0
        
        # 检查地理覆盖
        if request.location in ["全球", "国际"]:
            scale_score += 8
        elif request.location in ["中国", "亚洲", "欧洲", "北美"]:
            scale_score += 5
        else:
            scale_score += 2
            
        # 检查公司名称和描述中的规模关键词
        text_to_analyze = f"{request.companyName} {request.products}"
        if company_intel:
            text_to_analyze += f" {company_intel.company_description}"
            
        for scale, keywords in self.scale_keywords.items():
            keyword_count = sum(1 for keyword in keywords if keyword in text_to_analyze)
            if scale == "大型" and keyword_count > 0:
                scale_score += min(7, keyword_count * 2)
            elif scale == "中型" and keyword_count > 0:
                scale_score += min(3, keyword_count)
            elif scale == "小型" and keyword_count > 0:
                scale_score -= min(5, keyword_count * 2)
        
        return min(15, max(-15, scale_score))
    
    def _calculate_influence_score(self, request: BrandAnalysisRequest, company_intel: Optional[CompanyIntelligence]) -> int:
        """计算品牌影响力评分调整"""
        influence_score = 0
        
        # 分析公司名称知名度
        famous_companies = [
            "华为", "腾讯", "阿里巴巴", "百度", "字节跳动", "美团", "滴滴", "小米", "比亚迪", "蔚来",
            "苹果", "谷歌", "微软", "亚马逊", "特斯拉", "Meta", "Netflix", "Uber"
        ]
        
        if any(company in request.companyName for company in famous_companies):
            influence_score += 8
            
        # 分析描述文本中的影响力关键词
        text_to_analyze = f"{request.companyName} {request.products}"
        if company_intel:
            text_to_analyze += f" {company_intel.company_description} {company_intel.market_position}"
            
        for level, keywords in self.influence_keywords.items():
            keyword_count = sum(1 for keyword in keywords if keyword in text_to_analyze)
            if level == "高" and keyword_count > 0:
                influence_score += min(5, keyword_count)
            elif level == "中" and keyword_count > 0:
                influence_score += min(2, keyword_count)
        
        return min(10, max(-5, influence_score))
    
    def _calculate_tech_score(self, request: BrandAnalysisRequest, company_intel: Optional[CompanyIntelligence]) -> int:
        """计算技术能力评分调整"""
        tech_score = 0
        
        # 分析产品/服务中的技术关键词
        text_to_analyze = request.products.lower()
        if company_intel:
            text_to_analyze += " " + " ".join(company_intel.technology_stack).lower()
            text_to_analyze += " " + " ".join(company_intel.key_products).lower()
            
        for tech_keyword, points in self.tech_keywords.items():
            if tech_keyword.lower() in text_to_analyze:
                tech_score += min(points // 3, 3)  # 限制单个关键词贡献
        
        # 科技互联网行业额外加分
        if request.industry == "科技互联网":
            tech_score += 2
            
        return min(8, max(-3, tech_score))
    
    def _calculate_market_position_score(self, company_intel: Optional[CompanyIntelligence]) -> int:
        """计算市场地位评分调整"""
        if not company_intel:
            return 0
            
        market_score = 0
        
        # 基于市场地位
        position_scores = {
            "领导者": 7,
            "挑战者": 4,
            "创新者": 3,
            "跟随者": 1,
            "市场参与者": 0
        }
        
        market_score += position_scores.get(company_intel.market_position, 0)
        
        # 基于竞争对手数量 (更多竞争对手意味着更活跃的市场)
        competitor_count = len(company_intel.competitive_landscape)
        if competitor_count >= 5:
            market_score += 2
        elif competitor_count >= 3:
            market_score += 1
            
        return min(7, max(-3, market_score))
    
    def _calculate_ai_analysis_score(self, ai_results: List[AIAnalysisResult]) -> int:
        """基于AI分析结果计算调整分"""
        if not ai_results:
            return -5  # 没有AI分析结果，扣分
            
        avg_sentiment = sum(result.sentiment_score for result in ai_results) / len(ai_results)
        avg_quality = sum(result.context_quality for result in ai_results) / len(ai_results)
        
        # 基于情感分数调整
        sentiment_adjustment = int((avg_sentiment - 3.0) * 2)  # -6到4分
        
        # 基于上下文质量调整
        quality_adjustment = int((avg_quality - 0.7) * 10)  # -7到3分
        
        total_adjustment = sentiment_adjustment + quality_adjustment
        return min(10, max(-10, total_adjustment))
    
    def _calculate_financial_score(self, company_intel: Optional[CompanyIntelligence]) -> int:
        """基于财务信息计算调整分"""
        if not company_intel or not company_intel.financial_highlights:
            return 0
            
        financial_score = 0
        
        # 检查是否有营收信息
        if 'revenue' in company_intel.financial_highlights:
            revenue_text = company_intel.financial_highlights['revenue']
            if '亿' in revenue_text:
                # 提取数字
                numbers = re.findall(r'(\d+(?:\.\d+)?)', revenue_text)
                if numbers:
                    revenue_value = float(numbers[0])
                    if revenue_value >= 1000:  # 千亿级
                        financial_score += 5
                    elif revenue_value >= 100:  # 百亿级
                        financial_score += 3
                    elif revenue_value >= 10:   # 十亿级
                        financial_score += 1
        
        # 检查估值信息
        if 'valuation' in company_intel.financial_highlights:
            financial_score += 2
            
        return min(5, financial_score)
    
    def _calculate_sentiment_score(self, ai_results: List[AIAnalysisResult], final_score: int) -> float:
        """基于最终分数和AI结果计算情感分数"""
        if ai_results:
            base_sentiment = sum(result.sentiment_score for result in ai_results) / len(ai_results)
        else:
            # 基于最终分数估算情感分数
            base_sentiment = 2.5 + (final_score - 60) / 40 * 1.5  # 60分对应3.0，80分对应4.25
            
        # 添加一些随机性，让不同公司有不同的情感分数
        company_hash = hash(str(ai_results)) % 100
        sentiment_variation = (company_hash - 50) / 500  # -0.1到0.1的变化
        
        final_sentiment = base_sentiment + sentiment_variation
        return round(max(1.0, min(5.0, final_sentiment)), 1)
    
    def _calculate_share_of_voice(self, final_score: int, scale_adjustment: int) -> int:
        """基于最终分数和规模计算声量份额"""
        base_share = max(15, min(85, final_score - 5))
        
        # 基于规模调整声量
        scale_bonus = max(0, min(15, scale_adjustment))
        
        final_share = base_share + scale_bonus
        return min(85, max(15, final_share))
    
    def get_personalized_themes(self, request: BrandAnalysisRequest, company_intel: Optional[CompanyIntelligence]) -> List[str]:
        """生成个性化的叙事主题"""
        themes = []
        
        # 基于行业的主题
        industry_themes = {
            "科技互联网": ["技术创新", "数字化转型", "用户体验"],
            "制造业": ["制造工艺", "质量控制", "工业4.0"],
            "金融服务": ["金融创新", "风险管理", "客户服务"],
            "零售电商": ["消费者体验", "供应链管理", "品牌价值"],
            "汽车": ["智能制造", "新能源", "自动驾驶技术"],
            "教育培训": ["教育创新", "人才培养", "在线教育"],
            "医疗健康": ["医疗技术", "健康管理", "患者关怀"]
        }
        
        themes.extend(industry_themes.get(request.industry, ["行业专长", "服务质量"])[:2])
        
        # 基于产品/服务的主题
        product_themes = {
            "AI": "人工智能领导力",
            "云计算": "云服务创新",
            "电商": "电商平台优势", 
            "搜索": "搜索技术领先",
            "社交": "社交平台影响力",
            "汽车": "汽车技术创新",
            "手机": "移动技术优势",
            "游戏": "娱乐内容创新"
        }
        
        for keyword, theme in product_themes.items():
            if keyword in request.products:
                themes.append(theme)
                break
        
        # 基于公司规模的主题
        if request.location in ["全球", "国际"]:
            themes.append("全球市场影响力")
        
        # 基于公司情报的主题
        if company_intel:
            if len(company_intel.technology_stack) >= 3:
                themes.append("多元技术能力")
            if company_intel.market_position == "领导者":
                themes.append("市场领导地位")
        
        return themes[:4]