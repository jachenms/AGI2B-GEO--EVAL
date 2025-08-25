// Mock data for Chinese Brand Analysis website
export const mockAnalysisResults = {
  "华为技术": {
    overallScore: 85,
    brandArchetype: "科技领导者",
    sentiment: {
      overall: "积极",
      score: 4.2,
      breakdown: {
        ChatGPT: 4.1,
        Perplexity: 4.3,
        Gemini: 4.2
      }
    },
    competitivePosition: "领导者",
    shareOfVoice: 68,
    narrativeThemes: [
      "5G技术创新",
      "全球通信设备领导者", 
      "企业数字化转型",
      "云计算解决方案"
    ],
    strengths: [
      "强大的技术研发能力",
      "全球市场覆盖",
      "完整的产品生态",
      "品牌知名度高"
    ],
    improvements: [
      "加强海外市场品牌建设",
      "提升消费者产品认知",
      "优化AI搜索内容策略"
    ]
  },
  "腾讯": {
    overallScore: 82,
    brandArchetype: "数字生态建设者",
    sentiment: {
      overall: "积极",
      score: 4.0,
      breakdown: {
        ChatGPT: 3.9,
        Perplexity: 4.1,
        Gemini: 4.0
      }
    },
    competitivePosition: "领导者",
    shareOfVoice: 72,
    narrativeThemes: [
      "社交媒体平台",
      "数字娱乐内容",
      "移动支付解决方案",
      "云计算服务"
    ],
    strengths: [
      "强大的用户基础",
      "多元化业务布局",
      "技术创新能力",
      "数字生态完整"
    ],
    improvements: [
      "提升国际品牌影响力",
      "优化B2B市场表现",
      "加强AI技术展示"
    ]
  }
};

export const mockCompetitors = [
  { name: "苹果", score: 88, position: "挑战者" },
  { name: "三星", score: 84, position: "领导者" },
  { name: "小米", score: 78, position: "挑战者" },
  { name: "OPPO", score: 75, position: "利基玩家" },
  { name: "vivo", score: 73, position: "利基玩家" }
];

export const industryCategories = [
  "科技互联网", "制造业", "金融服务", "零售电商", 
  "教育培训", "医疗健康", "房地产", "汽车", 
  "餐饮服务", "旅游酒店", "能源", "其他"
];

export const locationOptions = [
  "全球", "中国", "北京", "上海", "广州", "深圳",
  "杭州", "成都", "武汉", "西安", "南京", "苏州",
  "亚洲", "欧洲", "北美", "其他"
];

export const sampleBrands = [
  { name: "华为技术", location: "全球", industry: "科技互联网", products: "5G设备、智能手机、云计算服务" },
  { name: "腾讯", location: "全球", industry: "科技互联网", products: "社交软件、数字娱乐、云计算" },
  { name: "阿里巴巴", location: "全球", industry: "科技互联网", products: "电商平台、云计算、数字支付" },
  { name: "比亚迪", location: "全球", industry: "汽车", products: "新能源汽车、动力电池" },
  { name: "茅台", location: "中国", industry: "制造业", products: "白酒、酒类产品" }
];

export const aiEngines = [
  {
    name: "ChatGPT",
    logo: "🤖",
    description: "OpenAI开发的大型语言模型"
  },
  {
    name: "Perplexity",
    logo: "🔍", 
    description: "AI搜索引擎和问答平台"
  },
  {
    name: "Gemini",
    logo: "⚡",
    description: "Google开发的多模态AI模型"
  }
];