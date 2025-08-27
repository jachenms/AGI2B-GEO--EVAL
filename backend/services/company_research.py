import os
import asyncio
import requests
from bs4 import BeautifulSoup
from typing import Dict, List, Optional, Any
import json
from urllib.parse import urljoin, urlparse
import re
from datetime import datetime
from pydantic import BaseModel
import aiohttp
import time

class CompanyIntelligence(BaseModel):
    company_name: str
    official_website: Optional[str] = None
    company_description: str
    key_products: List[str]
    market_position: str
    recent_news: List[Dict[str, str]]
    social_media_presence: Dict[str, str]
    competitive_landscape: List[str]
    financial_highlights: Dict[str, Any]
    technology_stack: List[str]
    brand_messaging: List[str]
    target_audience: str
    geographic_presence: List[str]
    # 新增字段
    company_size: str
    founding_year: Optional[str] = None
    leadership_team: List[Dict[str, str]]
    investor_info: List[str]
    business_model: str
    key_partnerships: List[str]
    sustainability_initiatives: List[str]
    digital_presence_score: float
    online_reputation_score: float
    website_quality_metrics: Dict[str, Any]
    seo_performance: Dict[str, Any]
    content_strategy_analysis: Dict[str, Any]
    brand_voice_analysis: Dict[str, str]

class EnhancedCompanyResearcher:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
        self.perplexity_api_key = os.getenv('PERPLEXITY_API_KEY')
        self.openai_api_key = os.getenv('OPENAI_API_KEY')
        self.search_engines = [
            'https://www.google.com/search?q=',
            'https://www.bing.com/search?q=',
            'https://duckduckgo.com/?q='
        ]
        
    async def comprehensive_company_research(self, company_name: str, industry: str, location: str) -> CompanyIntelligence:
        """全面深度的公司研究和分析"""
        
        print(f"🔍 开始全面研究公司: {company_name}")
        
        # 并行执行多个搜索任务
        tasks = [
            self._find_official_website(company_name),
            self._search_company_info(company_name, industry, location),
            self._search_financial_info(company_name),
            self._search_news_and_media(company_name),
            self._analyze_digital_presence(company_name),
            self._search_leadership_info(company_name),
            self._analyze_competitive_landscape(company_name, industry)
        ]
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        official_website = results[0] if not isinstance(results[0], Exception) else None
        search_info = results[1] if not isinstance(results[1], Exception) else {}
        financial_info = results[2] if not isinstance(results[2], Exception) else {}
        news_info = results[3] if not isinstance(results[3], Exception) else {}
        digital_presence = results[4] if not isinstance(results[4], Exception) else {}
        leadership_info = results[5] if not isinstance(results[5], Exception) else {}
        competitive_info = results[6] if not isinstance(results[6], Exception) else {}
        
        # 如果找到官网，深度抓取网站信息
        website_info = {}
        if official_website:
            website_info = await self._deep_scrape_website(official_website)
        
        # 整合所有信息生成全面分析
        company_intel = await self._compile_enhanced_intelligence(
            company_name, official_website, website_info, search_info, 
            financial_info, news_info, digital_presence, leadership_info, 
            competitive_info, industry, location
        )
        
        print(f"✅ 完成公司研究: {company_name}")
        return company_intel
    
    async def _find_official_website(self, company_name: str) -> Optional[str]:
        """查找公司官网"""
        try:
            # 使用Perplexity搜索官网
            url = "https://api.perplexity.ai/chat/completions"
            
            headers = {
                "Authorization": f"Bearer {self.perplexity_api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "model": "llama-3.1-sonar-small-128k-online",
                "messages": [
                    {
                        "role": "user",
                        "content": f"What is the official website URL for {company_name}? Please provide only the main website URL."
                    }
                ],
                "max_tokens": 200,
                "temperature": 0.1
            }
            
            response = requests.post(url, json=payload, headers=headers, timeout=30)
            
            if response.status_code == 200:
                result = response.json()
                content = result['choices'][0]['message']['content']
                
                # 提取URL
                url_pattern = r'https?://[^\s<>"\']+[^\s<>"\'.,)]'
                urls = re.findall(url_pattern, content)
                
                if urls:
                    # 返回第一个看起来像官网的URL
                    for url in urls:
                        if any(domain in url.lower() for domain in [company_name.lower().replace(' ', ''), 'official', 'www']):
                            return url
                    return urls[0]  # 如果没找到明确的官网，返回第一个URL
            
        except Exception as e:
            print(f"搜索官网失败: {str(e)}")
        
        # 备用方法：尝试常见的官网格式
        company_domain = company_name.lower().replace(' ', '').replace('公司', '').replace('集团', '')
        common_formats = [
            f"https://www.{company_domain}.com",
            f"https://www.{company_domain}.cn",
            f"https://{company_domain}.com",
            f"https://{company_domain}.cn"
        ]
        
        for url in common_formats:
            try:
                response = requests.head(url, headers=self.headers, timeout=10)
                if response.status_code == 200:
                    return url
            except:
                continue
        
        return None
    
    async def _deep_scrape_website(self, website_url: str) -> Dict[str, Any]:
        """深度抓取网站信息"""
        if not website_url:
            return {}
        
        try:
            async with aiohttp.ClientSession(headers=self.headers) as session:
                async with session.get(website_url, timeout=20) as response:
                    if response.status == 200:
                        content = await response.text()
                        soup = BeautifulSoup(content, 'html.parser')
                        
                        info = {
                            'title': soup.find('title').get_text() if soup.find('title') else '',
                            'description': '',
                            'keywords': [],
                            'content_analysis': {},
                            'technical_stack': [],
                            'contact_info': {},
                            'social_links': [],
                            'navigation_structure': [],
                            'content_quality_score': 0,
                            'seo_elements': {},
                            'page_structure': {}
                        }
                        
                        # SEO元素分析
                        info['seo_elements'] = self._analyze_seo_elements(soup)
                        
                        # 内容质量分析
                        info['content_analysis'] = self._analyze_content_quality(soup)
                        
                        # 技术栈检测
                        info['technical_stack'] = self._detect_technology_stack(content, soup)
                        
                        # 社交媒体链接
                        info['social_links'] = self._extract_social_media_links(soup)
                        
                        # 联系信息
                        info['contact_info'] = self._extract_contact_info(soup)
                        
                        # 导航结构
                        info['navigation_structure'] = self._analyze_navigation(soup)
                        
                        return info
                        
        except Exception as e:
            print(f"深度网站抓取失败: {str(e)}")
            return {}
            
    async def _search_financial_info(self, company_name: str) -> Dict[str, Any]:
        """搜索财务信息"""
        try:
            url = "https://api.perplexity.ai/chat/completions"
            headers = {
                "Authorization": f"Bearer {self.perplexity_api_key}",
                "Content-Type": "application/json"
            }
            
            queries = [
                f"{company_name} 财务状况 营收 利润 融资 投资 2023 2024",
                f"{company_name} revenue funding valuation financial performance",
                f"{company_name} 上市公司 股价 市值 财报",
                f"{company_name} 投资方 投资轮次 估值 融资历史"
            ]
            
            financial_data = {}
            
            for i, query in enumerate(queries):
                payload = {
                    "model": "llama-3.1-sonar-small-128k-online",
                    "messages": [{"role": "user", "content": query}],
                    "max_tokens": 800,
                    "temperature": 0.2
                }
                
                async with aiohttp.ClientSession() as session:
                    async with session.post(url, json=payload, headers=headers, timeout=30) as response:
                        if response.status == 200:
                            result = await response.json()
                            content = result['choices'][0]['message']['content']
                            financial_data[f'query_{i}'] = content
                
                await asyncio.sleep(1)  # 避免API限制
                
            return financial_data
            
        except Exception as e:
            print(f"财务信息搜索失败: {str(e)}")
            return {}
    
    async def _search_news_and_media(self, company_name: str) -> Dict[str, Any]:
        """搜索新闻和媒体报道"""
        try:
            url = "https://api.perplexity.ai/chat/completions"
            headers = {
                "Authorization": f"Bearer {self.perplexity_api_key}",
                "Content-Type": "application/json"
            }
            
            queries = [
                f"{company_name} 最新新闻 媒体报道 2024年",
                f"{company_name} 产品发布 重大事件 合作伙伴",
                f"{company_name} 行业分析 市场地位 竞争优势",
                f"{company_name} 用户评价 客户反馈 品牌声誉"
            ]
            
            news_data = {}
            
            for i, query in enumerate(queries):
                payload = {
                    "model": "llama-3.1-sonar-small-128k-online",
                    "messages": [{"role": "user", "content": query}],
                    "max_tokens": 1000,
                    "temperature": 0.3
                }
                
                async with aiohttp.ClientSession() as session:
                    async with session.post(url, json=payload, headers=headers, timeout=30) as response:
                        if response.status == 200:
                            result = await response.json()
                            content = result['choices'][0]['message']['content']
                            news_data[f'news_query_{i}'] = content
                
                await asyncio.sleep(1)
                
            return news_data
            
        except Exception as e:
            print(f"新闻媒体搜索失败: {str(e)}")
            return {}
    
    async def _analyze_digital_presence(self, company_name: str) -> Dict[str, Any]:
        """分析数字化存在和在线声誉"""
        try:
            url = "https://api.perplexity.ai/chat/completions"
            headers = {
                "Authorization": f"Bearer {self.perplexity_api_key}",
                "Content-Type": "application/json"
            }
            
            queries = [
                f"{company_name} 社交媒体 微博 微信 抖音 LinkedIn 存在度",
                f"{company_name} 在线评价 用户反馈 口碑 评分",
                f"{company_name} SEO表现 搜索排名 品牌知名度",
                f"{company_name} 数字化营销 内容策略 在线影响力"
            ]
            
            digital_data = {}
            
            for i, query in enumerate(queries):
                payload = {
                    "model": "llama-3.1-sonar-small-128k-online",
                    "messages": [{"role": "user", "content": query}],
                    "max_tokens": 800,
                    "temperature": 0.2
                }
                
                async with aiohttp.ClientSession() as session:
                    async with session.post(url, json=payload, headers=headers, timeout=30) as response:
                        if response.status == 200:
                            result = await response.json()
                            content = result['choices'][0]['message']['content']
                            digital_data[f'digital_query_{i}'] = content
                
                await asyncio.sleep(1)
                
            return digital_data
            
        except Exception as e:
            print(f"数字化存在分析失败: {str(e)}")
            return {}
    
    async def _search_company_info(self, company_name: str, industry: str, location: str) -> Dict[str, Any]:
        """使用Perplexity搜索公司详细信息"""
        try:
            url = "https://api.perplexity.ai/chat/completions"
            
            headers = {
                "Authorization": f"Bearer {self.perplexity_api_key}",
                "Content-Type": "application/json"
            }
            
            search_queries = [
                f"{company_name} 公司简介 产品服务 市场地位",
                f"{company_name} 最新新闻 发展动态 2024 2025",
                f"{company_name} 竞争对手 行业排名 市场份额",
                f"{company_name} 财务状况 营收 估值"
            ]
            
            all_info = {
                'company_overview': '',
                'recent_developments': '',
                'competitive_analysis': '',
                'financial_info': ''
            }
            
            for i, query in enumerate(search_queries):
                payload = {
                    "model": "llama-3.1-sonar-small-128k-online",
                    "messages": [
                        {
                            "role": "user",
                            "content": query
                        }
                    ],
                    "max_tokens": 1000,
                    "temperature": 0.2
                }
                
                response = requests.post(url, json=payload, headers=headers, timeout=30)
                
                if response.status_code == 200:
                    result = response.json()
                    content = result['choices'][0]['message']['content']
                    
                    if i == 0:
                        all_info['company_overview'] = content
                    elif i == 1:
                        all_info['recent_developments'] = content
                    elif i == 2:
                        all_info['competitive_analysis'] = content
                    elif i == 3:
                        all_info['financial_info'] = content
                
                # 避免API频率限制
                await asyncio.sleep(2)
            
            return all_info
            
        except Exception as e:
            print(f"Perplexity搜索失败: {str(e)}")
            return {}
    
    def _analyze_seo_elements(self, soup: BeautifulSoup) -> Dict[str, Any]:
        """分析SEO元素"""
        seo_data = {
            'title_length': 0,
            'meta_description_length': 0,
            'h1_count': 0,
            'h2_count': 0,
            'has_meta_keywords': False,
            'alt_text_coverage': 0,
            'internal_links': 0,
            'external_links': 0
        }
        
        # 标题长度
        title = soup.find('title')
        if title:
            seo_data['title_length'] = len(title.get_text().strip())
        
        # Meta描述长度
        meta_desc = soup.find('meta', attrs={'name': 'description'})
        if meta_desc:
            seo_data['meta_description_length'] = len(meta_desc.get('content', ''))
        
        # 标题标签统计
        seo_data['h1_count'] = len(soup.find_all('h1'))
        seo_data['h2_count'] = len(soup.find_all('h2'))
        
        # Meta关键词
        meta_keywords = soup.find('meta', attrs={'name': 'keywords'})
        seo_data['has_meta_keywords'] = meta_keywords is not None
        
        # 图片Alt文本覆盖率
        images = soup.find_all('img')
        if images:
            images_with_alt = len([img for img in images if img.get('alt')])
            seo_data['alt_text_coverage'] = images_with_alt / len(images) * 100
        
        return seo_data
    
    def _analyze_content_quality(self, soup: BeautifulSoup) -> Dict[str, Any]:
        """分析内容质量"""
        
        text_content = soup.get_text()
        words = text_content.split()
        
        return {
            'word_count': len(words),
            'paragraph_count': len(soup.find_all('p')),
            'readability_score': self._calculate_readability_score(text_content),
            'content_depth': len([p for p in soup.find_all('p') if len(p.get_text().strip()) > 100]),
            'multimedia_elements': len(soup.find_all(['img', 'video', 'audio'])),
            'structured_data': len(soup.find_all(attrs={'itemtype': True}))
        }
    
    def _calculate_readability_score(self, text: str) -> float:
        """简单的可读性评分"""
        if not text:
            return 0
        
        sentences = len(re.split(r'[.!?。！？]', text))
        words = len(text.split())
        
        if sentences == 0:
            return 0
        
        # 简化的可读性评分（基于平均句子长度）
        avg_sentence_length = words / sentences
        
        if avg_sentence_length < 15:
            return 90  # 很容易读
        elif avg_sentence_length < 25:
            return 70  # 容易读
        elif avg_sentence_length < 35:
            return 50  # 中等
        else:
            return 30  # 难读
    
    def _detect_technology_stack(self, content: str, soup: BeautifulSoup) -> List[str]:
        """检测技术栈"""
        technologies = []
        
        # 检测常见框架和技术
        tech_patterns = {
            'React': r'react',
            'Vue.js': r'vue\.js|vuejs',
            'Angular': r'angular',
            'jQuery': r'jquery',
            'Bootstrap': r'bootstrap',
            'WordPress': r'wp-content|wordpress',
            'Shopify': r'shopify',
            'Google Analytics': r'google-analytics|gtag',
            'Facebook Pixel': r'facebook\.net|fbevents',
            'WeChat': r'weixin|wechat'
        }
        
        content_lower = content.lower()
        
        for tech, pattern in tech_patterns.items():
            if re.search(pattern, content_lower):
                technologies.append(tech)
        
        # 检测脚本标签中的技术
        scripts = soup.find_all('script', src=True)
        for script in scripts:
            src = script.get('src', '').lower()
            for tech, pattern in tech_patterns.items():
                if re.search(pattern, src):
                    if tech not in technologies:
                        technologies.append(tech)
        
        return technologies
    
    def _extract_social_media_links(self, soup: BeautifulSoup) -> List[Dict[str, str]]:
        """提取社交媒体链接"""
        social_links = []
        
        social_patterns = {
            '微博': r'weibo\.com',
            '微信': r'weixin\.qq\.com|wechat',
            '抖音': r'douyin\.com|tiktok\.com',
            'LinkedIn': r'linkedin\.com',
            'Facebook': r'facebook\.com',
            'Twitter': r'twitter\.com|x\.com',
            'Instagram': r'instagram\.com',
            'YouTube': r'youtube\.com'
        }
        
        links = soup.find_all('a', href=True)
        
        for link in links:
            href = link.get('href', '')
            for platform, pattern in social_patterns.items():
                if re.search(pattern, href, re.IGNORECASE):
                    social_links.append({
                        'platform': platform,
                        'url': href,
                        'text': link.get_text().strip()
                    })
        
        return social_links
    
    def _extract_contact_info(self, soup: BeautifulSoup) -> Dict[str, Any]:
        """增强的联系信息提取"""
        contact_info = {}
        
        text_content = soup.get_text()
        
        # 邮箱
        emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text_content)
        if emails:
            contact_info['emails'] = list(set(emails))
        
        # 电话
        phone_patterns = [
            r'(\+86\s?)?\d{3,4}[-\s]?\d{4}[-\s]?\d{4}',  # 中国电话
            r'\+\d{1,3}[-\s]?\d{3,4}[-\s]?\d{3,4}[-\s]?\d{3,4}',  # 国际电话
            r'400[-\s]?\d{3}[-\s]?\d{4}'  # 400电话
        ]
        
        phones = []
        for pattern in phone_patterns:
            phones.extend(re.findall(pattern, text_content))
        
        if phones:
            contact_info['phones'] = list(set(phones))
        
        # 地址
        address_patterns = [
            r'[\u4e00-\u9fa5]{2,}市[\u4e00-\u9fa5]{2,}区[\u4e00-\u9fa5\d\s]{10,50}',  # 中国地址
            r'[\u4e00-\u9fa5]{2,}省[\u4e00-\u9fa5]{2,}市[\u4e00-\u9fa5\d\s]{5,30}'   # 省市地址
        ]
        
        addresses = []
        for pattern in address_patterns:
            addresses.extend(re.findall(pattern, text_content))
        
        if addresses:
            contact_info['addresses'] = list(set(addresses))
        
        return contact_info
    
    def _analyze_navigation(self, soup: BeautifulSoup) -> List[Dict[str, str]]:
        """分析导航结构"""
        navigation = []
        
        # 查找导航元素
        nav_elements = soup.find_all(['nav', 'header', 'menu'])
        nav_elements.extend(soup.find_all('ul', class_=lambda x: x and 'nav' in x.lower()))
        
        for nav in nav_elements:
            links = nav.find_all('a', href=True)
            for link in links:
                text = link.get_text().strip()
                href = link.get('href', '')
                
                if text and len(text) < 50:
                    navigation.append({
                        'text': text,
                        'url': href,
                        'type': 'navigation'
                    })
        
        return navigation[:20]  # 限制数量
    
    def _compile_company_intelligence(self, 
                                    company_name: str, 
                                    website: Optional[str], 
                                    website_info: Dict[str, Any], 
                                    search_info: Dict[str, Any],
                                    industry: str,
                                    location: str) -> CompanyIntelligence:
        """整合公司情报"""
        
        # 从搜索信息中提取结构化数据
        company_description = self._extract_description(search_info, website_info)
        key_products = self._extract_products(search_info, website_info)
        market_position = self._extract_market_position(search_info)
        recent_news = self._extract_recent_news(search_info)
        competitive_landscape = self._extract_competitors(search_info)
        financial_highlights = self._extract_financial_data(search_info)
        brand_messaging = self._extract_brand_messaging(website_info, search_info)
        
        return CompanyIntelligence(
            company_name=company_name,
            official_website=website,
            company_description=company_description,
            key_products=key_products,
            market_position=market_position,
            recent_news=recent_news,
            social_media_presence=self._extract_social_media(website_info),
            competitive_landscape=competitive_landscape,
            financial_highlights=financial_highlights,
            technology_stack=self._extract_technology(website_info, search_info),
            brand_messaging=brand_messaging,
            target_audience=self._extract_target_audience(search_info, industry),
            geographic_presence=[location] + self._extract_geographic_presence(search_info)
        )
    
    def _extract_description(self, search_info: Dict[str, Any], website_info: Dict[str, Any]) -> str:
        """提取公司描述"""
        # 优先使用网站meta描述
        if website_info.get('description'):
            return website_info['description']
        
        # 从搜索结果中提取
        overview = search_info.get('company_overview', '')
        if overview:
            # 提取第一段作为描述
            sentences = overview.split('。')
            return sentences[0] + '。' if sentences else overview[:200] + '...'
        
        return "暂未获取到详细公司描述"
    
    def _extract_products(self, search_info: Dict[str, Any], website_info: Dict[str, Any]) -> List[str]:
        """提取关键产品"""
        products = []
        
        # 从网站导航中提取产品
        nav_items = website_info.get('navigation_items', [])
        product_keywords = ['产品', '服务', '解决方案', 'products', 'services', 'solutions']
        
        for item in nav_items:
            if any(keyword in item.lower() for keyword in product_keywords):
                products.append(item)
        
        # 从搜索结果中提取
        overview = search_info.get('company_overview', '')
        product_patterns = [
            r'主要产品[：:](.*?)(?:[。.]|$)',
            r'产品包括[：:](.*?)(?:[。.]|$)',
            r'主营业务[：:](.*?)(?:[。.]|$)'
        ]
        
        for pattern in product_patterns:
            matches = re.findall(pattern, overview)
            for match in matches:
                products.extend([p.strip() for p in match.split('、') if p.strip()])
        
        return list(set(products))[:5]  # 限制为5个主要产品
    
    def _extract_market_position(self, search_info: Dict[str, Any]) -> str:
        """提取市场地位"""
        competitive_text = search_info.get('competitive_analysis', '')
        
        position_keywords = {
            '领导者': ['领先', '第一', '龙头', '领导者', '市场份额最大'],
            '挑战者': ['第二', '第三', '主要竞争者', '挑战者'],
            '创新者': ['创新', '新兴', '快速增长', '颠覆'],
            '跟随者': ['跟随', '传统', '稳定']
        }
        
        for position, keywords in position_keywords.items():
            if any(keyword in competitive_text for keyword in keywords):
                return position
        
        return '参与者'
    
    def _extract_recent_news(self, search_info: Dict[str, Any]) -> List[Dict[str, str]]:
        """提取最新新闻"""
        news = []
        developments = search_info.get('recent_developments', '')
        
        # 简单的新闻提取逻辑
        if developments:
            sentences = developments.split('。')
            for sentence in sentences[:3]:  # 取前3条
                if len(sentence.strip()) > 20:
                    news.append({
                        'title': sentence.strip() + '。',
                        'date': datetime.now().strftime('%Y-%m-%d'),
                        'source': '网络搜索'
                    })
        
        return news
    
    def _extract_competitors(self, search_info: Dict[str, Any]) -> List[str]:
        """提取竞争对手"""
        competitors = []
        competitive_text = search_info.get('competitive_analysis', '')
        
        # 使用正则表达式提取竞争对手
        competitor_patterns = [
            r'竞争对手[：:]([^。]+)',
            r'主要竞品[：:]([^。]+)',
            r'与([^、，。]+)竞争'
        ]
        
        for pattern in competitor_patterns:
            matches = re.findall(pattern, competitive_text)
            for match in matches:
                competitors.extend([c.strip() for c in match.split('、') if c.strip()])
        
        return list(set(competitors))[:5]
    
    def _extract_financial_data(self, search_info: Dict[str, Any]) -> Dict[str, Any]:
        """提取财务数据"""
        financial_text = search_info.get('financial_info', '')
        
        financial_data = {}
        
        # 提取营收信息
        revenue_patterns = [
            r'营收[：:]?(\d+(?:\.\d+)?[亿万千]+)',
            r'收入[：:]?(\d+(?:\.\d+)?[亿万千]+)',
            r'销售额[：:]?(\d+(?:\.\d+)?[亿万千]+)'
        ]
        
        for pattern in revenue_patterns:
            matches = re.findall(pattern, financial_text)
            if matches:
                financial_data['revenue'] = matches[0]
                break
        
        # 提取估值信息
        valuation_patterns = [
            r'估值[：:]?(\d+(?:\.\d+)?[亿万千]+)',
            r'市值[：:]?(\d+(?:\.\d+)?[亿万千]+)'
        ]
        
        for pattern in valuation_patterns:
            matches = re.findall(pattern, financial_text)
            if matches:
                financial_data['valuation'] = matches[0]
                break
        
        return financial_data
    
    def _extract_social_media(self, website_info: Dict[str, Any]) -> Dict[str, str]:
        """提取社交媒体信息"""
        # 这里可以扩展来检测网站上的社交媒体链接
        return {}
    
    def _extract_technology(self, website_info: Dict[str, Any], search_info: Dict[str, Any]) -> List[str]:
        """提取技术栈信息"""
        tech_keywords = ['AI', '人工智能', '云计算', '大数据', '区块链', '物联网', '5G', '机器学习']
        technologies = []
        
        # 从网站内容中提取
        content_text = ' '.join(website_info.get('content_snippets', []))
        overview_text = search_info.get('company_overview', '')
        
        full_text = content_text + ' ' + overview_text
        
        for tech in tech_keywords:
            if tech in full_text:
                technologies.append(tech)
        
        return technologies
    
    def _extract_brand_messaging(self, website_info: Dict[str, Any], search_info: Dict[str, Any]) -> List[str]:
        """提取品牌信息"""
        messaging = []
        
        # 从网站标题和描述中提取
        if website_info.get('title'):
            messaging.append(website_info['title'])
        
        if website_info.get('description'):
            messaging.append(website_info['description'])
        
        # 从内容片段中提取关键信息
        content_snippets = website_info.get('content_snippets', [])
        for snippet in content_snippets[:3]:
            if len(snippet) > 10 and len(snippet) < 100:
                messaging.append(snippet)
        
        return messaging[:5]
    
    def _extract_target_audience(self, search_info: Dict[str, Any], industry: str) -> str:
        """提取目标受众"""
        # 基于行业的默认目标受众
        industry_audiences = {
            '科技互联网': '企业客户和个人用户',
            '制造业': '工业客户和经销商',
            '金融服务': '企业和个人投资者',
            '零售电商': '消费者',
            '教育培训': '学生和职场人士',
            '医疗健康': '患者和医疗机构'
        }
        
        return industry_audiences.get(industry, '广泛的市场用户群体')
    
    def _extract_geographic_presence(self, search_info: Dict[str, Any]) -> List[str]:
        """提取地理覆盖"""
        geographic_keywords = ['全球', '国际', '北美', '欧洲', '亚洲', '中国', '美国', '日本']
        presence = []
        
        overview_text = search_info.get('company_overview', '')
        
        for geo in geographic_keywords:
            if geo in overview_text:
                presence.append(geo)
        
        return presence[:3]
    def _analyze_seo_elements(self, soup) -> Dict[str, Any]:
        """分析SEO元素"""
        seo_elements = {}
        
        # 标题标签
        title_tag = soup.find('title')
        seo_elements['title'] = title_tag.get_text() if title_tag else ''
        seo_elements['title_length'] = len(seo_elements['title'])
        
        # Meta描述
        meta_desc = soup.find('meta', attrs={'name': 'description'})
        seo_elements['meta_description'] = meta_desc.get('content', '') if meta_desc else ''
        seo_elements['meta_description_length'] = len(seo_elements['meta_description'])
        
        # Meta关键词
        meta_keywords = soup.find('meta', attrs={'name': 'keywords'})
        seo_elements['meta_keywords'] = meta_keywords.get('content', '').split(',') if meta_keywords else []
        
        # H1标签
        h1_tags = soup.find_all('h1')
        seo_elements['h1_tags'] = [h1.get_text().strip() for h1 in h1_tags]
        seo_elements['h1_count'] = len(h1_tags)
        
        # 图片alt属性
        img_tags = soup.find_all('img')
        seo_elements['images_without_alt'] = len([img for img in img_tags if not img.get('alt')])
        seo_elements['total_images'] = len(img_tags)
        
        return seo_elements
    
    def _analyze_content_quality(self, soup) -> Dict[str, Any]:
        """分析内容质量"""
        content_analysis = {}
        
        # 文本内容统计
        text_content = soup.get_text()
        content_analysis['total_text_length'] = len(text_content)
        content_analysis['word_count'] = len(text_content.split())
        
        # 段落分析
        paragraphs = soup.find_all('p')
        content_analysis['paragraph_count'] = len(paragraphs)
        content_analysis['avg_paragraph_length'] = sum(len(p.get_text()) for p in paragraphs) / len(paragraphs) if paragraphs else 0
        
        # 标题结构
        headings = soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'])
        content_analysis['heading_count'] = len(headings)
        content_analysis['heading_structure'] = {f'h{i}': len(soup.find_all(f'h{i}')) for i in range(1, 7)}
        
        # 链接分析
        links = soup.find_all('a', href=True)
        internal_links = [link for link in links if not link['href'].startswith('http')]
        external_links = [link for link in links if link['href'].startswith('http')]
        
        content_analysis['total_links'] = len(links)
        content_analysis['internal_links'] = len(internal_links)
        content_analysis['external_links'] = len(external_links)
        
        # 内容质量评分 (简单算法)
        quality_score = 0
        if content_analysis['word_count'] > 300:
            quality_score += 20
        if content_analysis['heading_count'] > 3:
            quality_score += 15
        if content_analysis['paragraph_count'] > 5:
            quality_score += 15
        if content_analysis['internal_links'] > 5:
            quality_score += 10
        
        content_analysis['quality_score'] = min(quality_score, 100)
        
        return content_analysis
    
    def _detect_technology_stack(self, content: str, soup) -> List[str]:
        """检测技术栈"""
        technologies = []
        
        # 检查HTML中的技术指标
        scripts = soup.find_all('script')
        for script in scripts:
            src = script.get('src', '')
            if 'react' in src.lower():
                technologies.append('React')
            elif 'vue' in src.lower():
                technologies.append('Vue.js')
            elif 'angular' in src.lower():
                technologies.append('Angular')
            elif 'jquery' in src.lower():
                technologies.append('jQuery')
        
        # 检查meta标签中的生成器信息
        generator = soup.find('meta', attrs={'name': 'generator'})
        if generator:
            gen_content = generator.get('content', '').lower()
            if 'wordpress' in gen_content:
                technologies.append('WordPress')
            elif 'drupal' in gen_content:
                technologies.append('Drupal')
            elif 'shopify' in gen_content:
                technologies.append('Shopify')
        
        # 检查CSS框架
        css_links = soup.find_all('link', rel='stylesheet')
        for css in css_links:
            href = css.get('href', '').lower()
            if 'bootstrap' in href:
                technologies.append('Bootstrap')
            elif 'tailwind' in href:
                technologies.append('Tailwind CSS')
        
        # 检查内容中的技术关键词
        tech_keywords = {
            'AI': ['人工智能', 'artificial intelligence', 'machine learning', '机器学习'],
            'Cloud Computing': ['云计算', 'cloud computing', 'AWS', 'Azure', '阿里云'],
            'Big Data': ['大数据', 'big data', 'hadoop', 'spark'],
            'Blockchain': ['区块链', 'blockchain', 'bitcoin', '比特币'],
            'IoT': ['物联网', 'internet of things', 'iot'],
            'Mobile': ['移动应用', 'mobile app', 'ios', 'android']
        }
        
        content_lower = content.lower()
        for tech, keywords in tech_keywords.items():
            if any(keyword in content_lower for keyword in keywords):
                technologies.append(tech)
        
        return list(set(technologies))
    
    def _extract_social_media_links(self, soup) -> List[Dict[str, str]]:
        """提取社交媒体链接"""
        social_links = []
        
        social_platforms = {
            'facebook': ['facebook.com', 'fb.com'],
            'twitter': ['twitter.com', 'x.com'],
            'linkedin': ['linkedin.com'],
            'instagram': ['instagram.com'],
            'youtube': ['youtube.com', 'youtu.be'],
            'weibo': ['weibo.com'],
            'wechat': ['weixin.qq.com'],
            'tiktok': ['tiktok.com', 'douyin.com']
        }
        
        links = soup.find_all('a', href=True)
        for link in links:
            href = link['href'].lower()
            for platform, domains in social_platforms.items():
                if any(domain in href for domain in domains):
                    social_links.append({
                        'platform': platform,
                        'url': link['href'],
                        'text': link.get_text().strip()
                    })
                    break
        
        return social_links
    
    def _extract_contact_info(self, soup) -> Dict[str, Any]:
        """提取联系信息"""
        contact_info = {}
        text_content = soup.get_text()
        
        # 提取邮箱
        emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text_content)
        if emails:
            contact_info['emails'] = list(set(emails))
        
        # 提取电话号码
        phone_patterns = [
            r'(\+?\d{1,3}[-.\s]?)?\(?\d{3,4}\)?[-.\s]?\d{3,4}[-.\s]?\d{3,4}',
            r'\d{3}-\d{4}-\d{4}',
            r'\d{11}'
        ]
        
        phones = []
        for pattern in phone_patterns:
            phones.extend(re.findall(pattern, text_content))
        
        if phones:
            contact_info['phones'] = list(set(phones))
        
        # 提取地址信息
        address_keywords = ['地址', 'address', '位于', 'located']
        for keyword in address_keywords:
            if keyword in text_content:
                # 简单的地址提取逻辑
                lines = text_content.split('\n')
                for line in lines:
                    if keyword in line and len(line) > 10 and len(line) < 200:
                        contact_info['address'] = line.strip()
                        break
        
        return contact_info
    
    def _analyze_navigation(self, soup) -> List[Dict[str, str]]:
        """分析导航结构"""
        navigation_structure = []
        
        # 查找导航元素
        nav_selectors = ['nav', '.navbar', '.navigation', '.menu', '#menu', '#nav']
        
        for selector in nav_selectors:
            nav_elements = soup.select(selector)
            for nav in nav_elements:
                links = nav.find_all('a', href=True)
                for link in links:
                    text = link.get_text().strip()
                    href = link.get('href', '')
                    if text and len(text) < 50:
                        navigation_structure.append({
                            'text': text,
                            'url': href,
                            'type': 'navigation'
                        })
        
        # 如果没找到专门的导航，查找页面顶部的链接
        if not navigation_structure:
            all_links = soup.find_all('a', href=True, limit=20)
            for link in all_links:
                text = link.get_text().strip()
                href = link.get('href', '')
                if text and len(text) < 30 and not href.startswith('mailto:'):
                    navigation_structure.append({
                        'text': text,
                        'url': href,
                        'type': 'general_link'
                    })
        
        return navigation_structure[:15]  # 限制数量
    async def _search_leadership_info(self, company_name: str) -> Dict[str, Any]:
        """搜索领导团队信息"""
        try:
            url = "https://api.perplexity.ai/chat/completions"
            headers = {
                "Authorization": f"Bearer {self.perplexity_api_key}",
                "Content-Type": "application/json"
            }
            
            queries = [
                f"{company_name} 创始人 CEO 高管团队 领导层",
                f"{company_name} founder CEO executive team leadership",
                f"{company_name} 管理层 董事会 投资人 股东",
                f"{company_name} 公司历史 发展历程 里程碑"
            ]
            
            leadership_data = {}
            
            for i, query in enumerate(queries):
                payload = {
                    "model": "llama-3.1-sonar-small-128k-online",
                    "messages": [{"role": "user", "content": query}],
                    "max_tokens": 800,
                    "temperature": 0.2
                }
                
                async with aiohttp.ClientSession() as session:
                    async with session.post(url, json=payload, headers=headers, timeout=30) as response:
                        if response.status == 200:
                            result = await response.json()
                            content = result['choices'][0]['message']['content']
                            leadership_data[f'leadership_query_{i}'] = content
                
                await asyncio.sleep(1)
                
            return leadership_data
            
        except Exception as e:
            print(f"领导团队信息搜索失败: {str(e)}")
            return {}
    
    async def _analyze_competitive_landscape(self, company_name: str, industry: str) -> Dict[str, Any]:
        """分析竞争格局"""
        try:
            url = "https://api.perplexity.ai/chat/completions"
            headers = {
                "Authorization": f"Bearer {self.perplexity_api_key}",
                "Content-Type": "application/json"
            }
            
            queries = [
                f"{company_name} 竞争对手 {industry} 市场格局 竞争分析",
                f"{company_name} competitors {industry} market analysis competitive landscape",
                f"{company_name} 市场份额 行业排名 竞争优势 差异化",
                f"{industry} 行业趋势 市场规模 增长前景 主要玩家"
            ]
            
            competitive_data = {}
            
            for i, query in enumerate(queries):
                payload = {
                    "model": "llama-3.1-sonar-small-128k-online",
                    "messages": [{"role": "user", "content": query}],
                    "max_tokens": 1000,
                    "temperature": 0.2
                }
                
                async with aiohttp.ClientSession() as session:
                    async with session.post(url, json=payload, headers=headers, timeout=30) as response:
                        if response.status == 200:
                            result = await response.json()
                            content = result['choices'][0]['message']['content']
                            competitive_data[f'competitive_query_{i}'] = content
                
                await asyncio.sleep(1)
                
            return competitive_data
            
        except Exception as e:
            print(f"竞争格局分析失败: {str(e)}")
            return {}
    async def _compile_enhanced_intelligence(self, 
                                           company_name: str, 
                                           official_website: Optional[str], 
                                           website_info: Dict[str, Any], 
                                           search_info: Dict[str, Any],
                                           financial_info: Dict[str, Any],
                                           news_info: Dict[str, Any],
                                           digital_presence: Dict[str, Any],
                                           leadership_info: Dict[str, Any],
                                           competitive_info: Dict[str, Any],
                                           industry: str,
                                           location: str) -> CompanyIntelligence:
        """编译增强的公司情报"""
        
        # 基础信息提取 - 使用现有方法或简化版本
        company_description = self._extract_description(search_info, website_info)
        key_products = self._extract_products(search_info, website_info)
        market_position = self._extract_market_position(competitive_info)
        recent_news = self._extract_recent_news(search_info)
        competitive_landscape = self._extract_competitors(competitive_info)
        financial_highlights = self._extract_financial_data(financial_info)
        
        # 新增字段提取 - 简化实现
        company_size = "未知"
        founding_year = None
        leadership_team = []
        investor_info = []
        business_model = "未知"
        key_partnerships = []
        sustainability_initiatives = []
        
        # 数字化分析 - 简化实现
        digital_presence_score = 0.0
        online_reputation_score = 0.0
        website_quality_metrics = website_info.get('content_analysis', {})
        seo_performance = website_info.get('seo_elements', {})
        content_strategy_analysis = {}
        brand_voice_analysis = {}
        
        return CompanyIntelligence(
            company_name=company_name,
            official_website=official_website,
            company_description=company_description,
            key_products=key_products,
            market_position=market_position,
            recent_news=recent_news,
            social_media_presence=self._extract_social_media(website_info),
            competitive_landscape=competitive_landscape,
            financial_highlights=financial_highlights,
            technology_stack=website_info.get('technical_stack', []),
            brand_messaging=self._extract_brand_messaging(website_info, search_info),
            target_audience=self._extract_target_audience(search_info, industry),
            geographic_presence=[location] + self._extract_geographic_presence(search_info),
            # 新增字段
            company_size=company_size,
            founding_year=founding_year,
            leadership_team=leadership_team,
            investor_info=investor_info,
            business_model=business_model,
            key_partnerships=key_partnerships,
            sustainability_initiatives=sustainability_initiatives,
            digital_presence_score=digital_presence_score,
            online_reputation_score=online_reputation_score,
            website_quality_metrics=website_quality_metrics,
            seo_performance=seo_performance,
            content_strategy_analysis=content_strategy_analysis,
            brand_voice_analysis=brand_voice_analysis
        )