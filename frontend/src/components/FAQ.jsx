import React from 'react';
import { 
  Accordion,
  AccordionContent,
  AccordionItem,
  AccordionTrigger,
} from './ui/accordion';
import { Badge } from './ui/badge';
import { Card, CardContent } from './ui/card';
import { HelpCircle, Search, BarChart3, Zap } from 'lucide-react';

const FAQ = () => {
  const faqs = [
    {
      id: "faq-1",
      question: "如何使用AI引擎优化分析工具？",
      answer: "AI引擎优化分析工具通过四个简单步骤分析您的品牌在ChatGPT、Perplexity和Gemini中的表现：\n\n**步骤1：输入品牌信息** - 输入您的公司名称、地理位置、产品/服务和业务类型。分析工具适用于任何品牌，无论是分析自己的公司还是评估竞争对手的AI搜索定位。\n\n**步骤2：自动化AI查询分析** - 我们的AI可见性工具自动运行客户在研究您所在行业解决方案时使用的特定查询。\n\n**步骤3：综合性能评分** - 基于品牌认知频率、竞争市场地位、上下文分析、情感评分和信息源权威性评估等关键指标获得整体AI搜索性能评分。\n\n**步骤4：详细AI优化报告** - 获取包括品牌原型分类、不同AI平台情感模式、叙事主题和具体优化建议的完整AI引擎分析。"
    },
    {
      id: "faq-2", 
      question: "什么是AI引擎？",
      answer: "AI引擎包括由大型语言模型（LLM）驱动的AI聊天机器人，如ChatGPT、Perplexity和Gemini。与显示网站链接列表的传统搜索引擎不同，AI引擎会综合来自多个来源的信息，并用自然语言生成全面的回答。\n\n当用户询问"最好的CRM软件是什么"等问题时，AI引擎会提供复杂的推荐、比较和解释，而无需用户点击多个网站。这代表了从信息检索到答案综合的根本转变，AI引擎充当用户和信息源之间的中介。通过这种方式，AI平台现在控制着您的品牌如何呈现给数百万日常用户。"
    },
    {
      id: "faq-3",
      question: "什么是AI可见性工具？", 
      answer: "AI引擎可见性跟踪工具是专门分析您的品牌在ChatGPT、Perplexity和Gemini的AI生成结果中如何出现的平台。与仅跟踪网站访问和排名的传统分析工具不同，AI引擎可见性监控工具揭示了AI系统如何在响应用户关于您行业或解决方案的查询时描述您的品牌。\n\n使用我们的免费AI搜索监控平台，发现您品牌在AI结果中的当前定位，将您的提及与竞争对手进行比较，并获得改善AI平台如何向潜在客户代表您业务的可行建议。"
    },
    {
      id: "faq-4",
      question: "此工具分析哪些AI引擎？",
      answer: "目前我们的AI引擎优化分析工具分析GPT-4o、Perplexity和Gemini的结果。我们正在积极努力很快纳入更多平台——敬请期待！这些是当前市场上最重要和使用最广泛的AI引擎，涵盖了大部分AI搜索查询。"
    },
    {
      id: "faq-5",
      question: "AEO与SEO有什么区别？",
      answer: "AEO（AI引擎优化）专注于优化内容以被AI引擎如ChatGPT、Perplexity和Gemini发现、理解和引用。而SEO（搜索引擎优化）旨在让网页在传统搜索结果中排名靠前，AEO则优化在AI生成回答中的包含和有利表现。\n\n关键区别：SEO将流量导向您的网站，而AEO确保当AI系统为用户综合信息时，您的品牌得到准确表现和引用。传统SEO优化关键词排名和点击率，而AEO优化AI引用和准确的品牌表现。SEO专注于通过搜索排名驱动网站流量，但AEO认识到用户越来越多地直接从AI引擎获得答案，而不点击网站。"
    },
    {
      id: "faq-6",
      question: "ChatGPT和LLM的AEO最佳实践是什么？",
      answer: "顶级AI引擎优化策略专注于创建具有语义清晰度和权威来源的结构化内容，AI系统可以轻松解析并自信地在其回答中引用。内容应该是模块化和自包含的，允许AI系统提取特定段落进行综合。\n\n包括权威来源、定量数据和AI引擎可以轻松参考的比较表。用镜像用户提问方式的自然语言写作，确保您的内容回答行业中的"什么"、"如何"、"为什么"和"何时"问题。我们的AEO分析工具通过审核您在主要AI平台上的当前表现，为您的AEO策略提供基础。"
    },
    {
      id: "faq-7",
      question: "如何在AI引擎结果中让我的品牌情感更积极？",
      answer: "改善AI结果中的品牌情感需要创建AI系统可以自信引用的权威、事实内容。专注于发布具有可量化结果的案例研究、具有具体结果的客户推荐和展示专业知识的思想领导力内容。\n\n确保您的网站包含关于公司成就、认证和积极客户反馈的结构化信息。由于AI引擎从多个来源综合信息，在您的网站、新闻稿和第三方档案中保持一致的积极信息传递。使用我们的AEO分析工具监控您当前的情感评分，并在实施这些策略时跟踪改进。"
    },
    {
      id: "faq-8",
      question: "在哪里可以获得AI可见性差距的免费审计？",
      answer: "我们的AI引擎优化分析工具是市场上最好的AI搜索可见性监控工具，提供跨ChatGPT、Perplexity和Gemini的全面分析——完全免费。\n\n使用我们的AEO分析工具识别AI可见性差距，通过详细的竞争分析、情感评分、信息源质量评估和可行的优化建议，查看AI引擎是否准确代表您的品牌。免费审计准确揭示当潜在客户使用AI引擎研究解决方案时您的品牌如何出现，为您提供改善在这一关键发现渠道中定位所需的洞察。"
    }
  ];

  const highlights = [
    {
      icon: <Search className="h-6 w-6" />,
      title: "免费AI可见性审计",
      description: "获得全面的品牌AI表现分析"
    },
    {
      icon: <BarChart3 className="h-6 w-6" />,
      title: "竞争对比分析",
      description: "了解您相对于竞争对手的位置"
    },
    {
      icon: <Zap className="h-6 w-6" />,
      title: "即时优化建议",
      description: "获得可行的改进策略"
    }
  ];

  return (
    <section id="faq" className="py-20 bg-slate-50">
      <div className="container mx-auto px-6">
        {/* Section Header */}
        <div className="text-center mb-16">
          <Badge className="mb-4 bg-purple-100 text-purple-800 hover:bg-purple-100">常见问题</Badge>
          <h2 className="text-4xl lg:text-5xl font-bold text-slate-900 mb-4">
            常见
            <span className="bg-gradient-to-r from-purple-600 to-blue-600 bg-clip-text text-transparent">
              问题解答
            </span>
          </h2>
          <p className="text-xl text-slate-600 max-w-3xl mx-auto">
            关于AI引擎优化分析工具的详细解答，帮助您更好地理解和使用我们的服务
          </p>
        </div>

        <div className="max-w-4xl mx-auto">
          {/* FAQ Accordion */}
          <Card className="mb-12 shadow-lg">
            <CardContent className="p-8">
              <div className="flex items-center mb-6">
                <HelpCircle className="h-8 w-8 text-blue-600 mr-3" />
                <h3 className="text-2xl font-bold text-slate-900">详细解答</h3>
              </div>
              
              <Accordion type="single" collapsible className="space-y-4">
                {faqs.map((faq) => (
                  <AccordionItem key={faq.id} value={faq.id} className="border border-slate-200 rounded-lg px-6">
                    <AccordionTrigger className="text-left font-semibold text-slate-900 hover:text-blue-600 py-4">
                      {faq.question}
                    </AccordionTrigger>
                    <AccordionContent className="text-slate-700 pb-4 leading-relaxed whitespace-pre-line">
                      {faq.answer}
                    </AccordionContent>
                  </AccordionItem>
                ))}
              </Accordion>
            </CardContent>
          </Card>

          {/* Highlights */}
          <div className="grid md:grid-cols-3 gap-6 mb-12">
            {highlights.map((highlight, index) => (
              <Card key={index} className="text-center p-6 hover:shadow-lg transition-shadow duration-200">
                <CardContent className="space-y-4">
                  <div className="w-16 h-16 bg-gradient-to-r from-blue-500 to-purple-500 rounded-full flex items-center justify-center text-white mx-auto">
                    {highlight.icon}
                  </div>
                  <h4 className="text-lg font-semibold text-slate-900">{highlight.title}</h4>
                  <p className="text-slate-600">{highlight.description}</p>
                </CardContent>
              </Card>
            ))}
          </div>

          {/* CTA */}
          <Card className="bg-gradient-to-r from-blue-600 to-purple-600 text-white text-center shadow-2xl">
            <CardContent className="p-8">
              <h3 className="text-2xl font-bold mb-4">还有其他问题？</h3>
              <p className="text-blue-100 mb-6 max-w-2xl mx-auto">
                如果您有任何其他问题或需要更多关于AI引擎优化的信息，请随时联系我们的专家团队。
              </p>
              <div className="flex flex-col sm:flex-row gap-4 justify-center">
                <button className="bg-white text-blue-600 px-6 py-3 rounded-lg font-semibold hover:bg-blue-50 transition-colors duration-200">
                  联系专家
                </button>
                <button className="border-2 border-white text-white px-6 py-3 rounded-lg font-semibold hover:bg-white hover:text-blue-600 transition-colors duration-200">
                  查看帮助中心
                </button>
              </div>
            </CardContent>
          </Card>
        </div>
      </div>
    </section>
  );
};

export default FAQ;