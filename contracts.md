# 品牌AI分析工具 - 后端集成合约

## API 合约规范

### 1. 品牌分析 API
**端点**: `POST /api/analyze-brand`

**请求体**:
```json
{
  "companyName": "华为技术",
  "location": "全球", 
  "products": "5G设备、智能手机、云计算服务",
  "industry": "科技互联网"
}
```

**响应体**:
```json
{
  "id": "analysis_12345",
  "overallScore": 85,
  "brandArchetype": "科技领导者",
  "sentiment": {
    "overall": "积极",
    "score": 4.2,
    "breakdown": {
      "ChatGPT": 4.1,
      "Perplexity": 4.3,
      "Gemini": 4.2
    }
  },
  "competitivePosition": "领导者",
  "shareOfVoice": 68,
  "narrativeThemes": [
    "5G技术创新",
    "全球通信设备领导者",
    "企业数字化转型",
    "云计算解决方案"
  ],
  "strengths": [
    "强大的技术研发能力",
    "全球市场覆盖",
    "完整的产品生态",
    "品牌知名度高"
  ],
  "improvements": [
    "加强海外市场品牌建设",
    "提升消费者产品认知", 
    "优化AI搜索内容策略"
  ],
  "competitors": [
    {
      "name": "苹果",
      "score": 88,
      "position": "挑战者"
    },
    {
      "name": "三星", 
      "score": 84,
      "position": "领导者"
    }
  ],
  "createdAt": "2025-01-25T10:30:00Z"
}
```

### 2. PDF报告生成 API
**端点**: `GET /api/generate-report/{analysisId}`

**响应**: PDF文件流或下载链接

### 3. 获取分析历史 API  
**端点**: `GET /api/analysis-history`

**响应体**:
```json
{
  "analyses": [
    {
      "id": "analysis_12345",
      "companyName": "华为技术", 
      "overallScore": 85,
      "createdAt": "2025-01-25T10:30:00Z"
    }
  ]
}
```

## 当前Mock数据

**位置**: `/app/frontend/src/data/mockData.js`

**包含内容**:
- `mockAnalysisResults`: 预设的华为和腾讯品牌分析结果
- `mockCompetitors`: 竞争对手数据
- `industryCategories`: 行业分类选项
- `locationOptions`: 地理位置选项
- `sampleBrands`: 示例品牌数据

## 后端实现计划

### 1. 数据模型
```python
# Brand Analysis Model
class BrandAnalysis:
    - id: str
    - company_name: str
    - location: str
    - products: str
    - industry: str
    - overall_score: int
    - brand_archetype: str
    - sentiment: dict
    - competitive_position: str
    - share_of_voice: int
    - narrative_themes: list
    - strengths: list
    - improvements: list
    - competitors: list
    - created_at: datetime
```

### 2. 核心业务逻辑
- **AI引擎分析服务**: 集成ChatGPT、Perplexity、Gemini API
- **竞争分析算法**: 基于行业和地理位置的竞品对比
- **情感分析引擎**: 多维度品牌情感评估
- **报告生成服务**: 使用ReportLab生成专业PDF报告

### 3. 前后端集成

**替换Mock数据**:
1. 移除`/app/frontend/src/data/mockData.js`中的硬编码结果
2. 更新`Hero.jsx`中的`onAnalyze`函数调用后端API
3. 更新`Results.jsx`中的数据获取逻辑
4. 实现PDF下载功能

**API集成点**:
- 表单提交 → `POST /api/analyze-brand`
- 结果展示 → 使用API响应数据
- PDF下载 → `GET /api/generate-report/{id}`
- 历史记录 → `GET /api/analysis-history`

### 4. 数据流程
1. 用户填写品牌信息表单
2. 前端发送分析请求到后端
3. 后端调用AI引擎API进行分析
4. 存储分析结果到MongoDB
5. 返回结构化分析数据
6. 前端展示分析结果和图表
7. 用户可下载PDF报告

### 5. 错误处理
- API调用失败的重试机制
- 数据验证和错误提示
- 分析超时处理
- 用户友好的错误信息

## 技术栈
- **后端**: FastAPI + Python
- **数据库**: MongoDB
- **AI集成**: OpenAI GPT-4, Perplexity API, Google Gemini
- **PDF生成**: ReportLab
- **前端**: React + TypeScript
- **状态管理**: React Hooks