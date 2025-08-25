import React from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from './ui/card';
import { Badge } from './ui/badge';
import { 
  Target, 
  TrendingUp, 
  Users, 
  BarChart3, 
  Search, 
  Shield, 
  FileText, 
  Zap,
  Award,
  Eye
} from 'lucide-react';

const Features = () => {
  const features = [
    {
      icon: <Search className="h-6 w-6" />,
      title: "AI搜索表现分析",
      description: "深度分析您的品牌在ChatGPT、Perplexity和Gemini中的搜索表现，了解AI引擎如何解读您的品牌",
      highlights: ["搜索可见性", "提及频率", "上下文分析"],
      image: "https://images.unsplash.com/photo-1666875753105-c63a6f3bdc86?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1ODB8MHwxfHNlYXJjaHwxfHxkYXRhJTIwYW5hbHl0aWNzfGVufDB8fHx8MTc1NjA4OTc2N3ww&ixlib=rb-4.1.0&q=85"
    },
    {
      icon: <TrendingUp className="h-6 w-6" />,
      title: "竞争态势分析",
      description: "全面了解您在竞争对手中的位置，包括市场地位评估和声量份额对比",
      highlights: ["市场定位", "竞争对比", "声量分析"],
      image: "https://images.unsplash.com/photo-1551288049-bebda4e38f71?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1ODB8MHwxfHNlYXJjaHwzfHxkYXRhJTIwYW5hbHl0aWNzfGVufDB8fHx8MTc1NjA4OTc2N3ww&ixlib=rb-4.1.0&q=85"
    },
    {
      icon: <BarChart3 className="h-6 w-6" />,
      title: "品牌叙事感知分析",
      description: "深入理解AI引擎如何描述您的业务，识别关键叙事模式和主题关联",
      highlights: ["情感分析", "叙事模式", "主题关联"],
      image: "https://images.unsplash.com/photo-1460925895917-afdab827c52f?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1ODF8MHwxfHNlYXJjaHwzfHxidXNpbmVzcyUyMGFuYWx5c2lzfGVufDB8fHx8MTc1NjA4OTc1NXww&ixlib=rb-4.1.0&q=85"
    }
  ];

  const detailedFeatures = [
    {
      icon: <Target className="h-5 w-5" />,
      title: "市场定位评估",
      description: "基于AI系统对您与竞争对手的相对定位，将您的品牌归类为领导者、挑战者或利基玩家"
    },
    {
      icon: <Users className="h-5 w-5" />,
      title: "声量份额指标",
      description: "追踪您的品牌在AI生成回答中相比竞争对手的存在度和被提及频率"
    },
    {
      icon: <Eye className="h-5 w-5" />,
      title: "上下文品牌分析",
      description: "检查AI引擎在不同查询上下文中如何描述您的业务特征"
    },
    {
      icon: <Shield className="h-5 w-5" />,
      title: "信息源质量评估",
      description: "评估AI系统引用您品牌时所参考信息源的质量和权威性"
    },
    {
      icon: <FileText className="h-5 w-5" />,
      title: "数据丰富度评价",
      description: "评估您品牌在各数字渠道中信息的多样性和完整性"
    },
    {
      icon: <Zap className="h-5 w-5" />,
      title: "AI引擎性能最大化",
      description: "通过数据驱动的洞察获得具体的优化建议和改进策略"
    }
  ];

  return (
    <section id="features" className="py-20 bg-slate-50">
      <div className="container mx-auto px-6">
        {/* Section Header */}
        <div className="text-center mb-16">
          <Badge className="mb-4 bg-blue-100 text-blue-800 hover:bg-blue-100">功能特点</Badge>
          <h2 className="text-4xl lg:text-5xl font-bold text-slate-900 mb-4">
            全面的
            <span className="bg-gradient-to-r from-blue-600 to-cyan-600 bg-clip-text text-transparent">
              AI品牌分析
            </span>
          </h2>
          <p className="text-xl text-slate-600 max-w-3xl mx-auto">
            深入了解您的品牌在AI搜索引擎中的表现，获得竞争优势和优化建议
          </p>
        </div>

        {/* Main Features Grid */}
        <div className="grid lg:grid-cols-3 gap-8 mb-20">
          {features.map((feature, index) => (
            <Card key={index} className="group hover:shadow-xl transition-all duration-300 border-0 shadow-lg overflow-hidden">
              <div className="aspect-video relative overflow-hidden">
                <img
                  src={feature.image}
                  alt={feature.title}
                  className="w-full h-full object-cover group-hover:scale-110 transition-transform duration-300"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-black/60 to-transparent" />
                <div className="absolute bottom-4 left-4">
                  <div className="w-12 h-12 bg-white/20 backdrop-blur-sm rounded-lg flex items-center justify-center text-white">
                    {feature.icon}
                  </div>
                </div>
              </div>
              <CardHeader>
                <CardTitle className="text-xl text-slate-900">{feature.title}</CardTitle>
                <CardDescription className="text-slate-600 leading-relaxed">
                  {feature.description}
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="flex flex-wrap gap-2">
                  {feature.highlights.map((highlight, idx) => (
                    <Badge key={idx} variant="secondary" className="bg-slate-100 text-slate-700">
                      {highlight}
                    </Badge>
                  ))}
                </div>
              </CardContent>
            </Card>
          ))}
        </div>

        {/* Detailed Features */}
        <div className="bg-white rounded-2xl p-8 lg:p-12 shadow-lg">
          <div className="text-center mb-12">
            <h3 className="text-3xl font-bold text-slate-900 mb-4">深度分析能力</h3>
            <p className="text-lg text-slate-600">
              利用AI引擎优化分析工具的强大功能，全方位了解您的竞争地位
            </p>
          </div>

          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
            {detailedFeatures.map((feature, index) => (
              <div key={index} className="group p-6 rounded-xl hover:bg-slate-50 transition-colors duration-200">
                <div className="flex items-start space-x-4">
                  <div className="w-10 h-10 bg-gradient-to-r from-blue-500 to-cyan-500 rounded-lg flex items-center justify-center text-white group-hover:scale-110 transition-transform duration-200">
                    {feature.icon}
                  </div>
                  <div className="flex-1">
                    <h4 className="font-semibold text-slate-900 mb-2">{feature.title}</h4>
                    <p className="text-sm text-slate-600 leading-relaxed">{feature.description}</p>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* CTA Section */}
        <div className="mt-16 text-center">
          <div className="bg-gradient-to-r from-blue-600 to-cyan-600 rounded-2xl p-8 text-white">
            <div className="flex items-center justify-center mb-4">
              <Award className="h-8 w-8 mr-3" />
              <h3 className="text-2xl font-bold">准备提升您的AI引擎表现了吗？</h3>
            </div>
            <p className="text-blue-100 mb-6 max-w-2xl mx-auto">
              获取我们的完整指南，了解5个关键策略来优化您的品牌在AI引擎中的表现，超越竞争对手
            </p>
            <button className="bg-white text-blue-600 px-8 py-3 rounded-lg font-semibold hover:bg-blue-50 transition-colors duration-200">
              下载免费指南
            </button>
          </div>
        </div>
      </div>
    </section>
  );
};

export default Features;