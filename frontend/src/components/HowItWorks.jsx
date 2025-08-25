import React from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from './ui/card';
import { Badge } from './ui/badge';
import { Button } from './ui/button';
import { 
  FileInput, 
  Cog, 
  BarChart3, 
  FileText, 
  ArrowRight,
  CheckCircle,
  Clock,
  Zap
} from 'lucide-react';

const HowItWorks = ({ onStartAnalysis }) => {
  const steps = [
    {
      number: "01",
      icon: <FileInput className="h-6 w-6" />,
      title: "输入品牌信息",
      description: "输入您的公司名称、地理位置、产品/服务和行业类型。AI引擎优化分析工具适用于任何品牌——分析您自己的公司或评估竞争对手的AI搜索定位。",
      details: ["公司名称", "地理位置", "产品服务", "行业类别"],
      color: "from-blue-500 to-blue-600"
    },
    {
      number: "02", 
      icon: <Cog className="h-6 w-6" />,
      title: "自动化AI查询分析",
      description: "我们的AI可见性工具会自动运行您的客户在研究您所在行业解决方案时使用的特定查询，测试真实的客户研究模式。",
      details: ["行业关键词查询", "竞品对比分析", "用户搜索模式", "AI引擎响应"],
      color: "from-purple-500 to-purple-600"
    },
    {
      number: "03",
      icon: <BarChart3 className="h-6 w-6" />,
      title: "综合性能评分",
      description: "基于品牌认知频率、竞争市场地位、上下文分析、情感评分和信息源权威性评估等关键指标，获得整体AI搜索性能评分。",
      details: ["品牌认知度", "市场地位", "情感分析", "权威性评估"],
      color: "from-green-500 to-green-600"
    },
    {
      number: "04",
      icon: <FileText className="h-6 w-6" />,
      title: "详细AI优化报告",
      description: "获取您的完整AI引擎分析，包括品牌原型分类、不同AI平台的情感模式、AI系统与您品牌关联的叙事主题，以及提高AI可见性的具体优化建议。",
      details: ["品牌原型分析", "情感模式识别", "叙事主题总结", "优化建议"],
      color: "from-cyan-500 to-cyan-600"
    }
  ];

  const benefits = [
    { icon: <Clock className="h-5 w-5" />, text: "5分钟快速分析" },
    { icon: <CheckCircle className="h-5 w-5" />, text: "专业级报告" },
    { icon: <Zap className="h-5 w-5" />, text: "即时优化建议" }
  ];

  return (
    <section id="how-it-works" className="py-20 bg-white">
      <div className="container mx-auto px-6">
        {/* Section Header */}
        <div className="text-center mb-16">
          <Badge className="mb-4 bg-purple-100 text-purple-800 hover:bg-purple-100">使用方法</Badge>
          <h2 className="text-4xl lg:text-5xl font-bold text-slate-900 mb-4">
            如何使用
            <span className="bg-gradient-to-r from-purple-600 to-cyan-600 bg-clip-text text-transparent">
              AI分析工具
            </span>
          </h2>
          <p className="text-xl text-slate-600 max-w-3xl mx-auto mb-8">
            按照以下步骤评估您的品牌表现，了解其在ChatGPT、Perplexity和Gemini等生成式AI引擎中的表现
          </p>
          
          {/* Benefits */}
          <div className="flex justify-center items-center space-x-8 text-sm text-slate-600">
            {benefits.map((benefit, index) => (
              <div key={index} className="flex items-center space-x-2">
                <div className="text-green-500">
                  {benefit.icon}
                </div>
                <span>{benefit.text}</span>
              </div>
            ))}
          </div>
        </div>

        {/* Steps */}
        <div className="relative">
          {/* Connection Line */}
          <div className="hidden lg:block absolute top-1/2 left-0 right-0 h-0.5 bg-gradient-to-r from-blue-200 via-purple-200 via-green-200 to-cyan-200 transform -translate-y-1/2 z-0"></div>
          
          <div className="grid lg:grid-cols-4 gap-8 relative z-10">
            {steps.map((step, index) => (
              <Card key={index} className="group hover:shadow-xl transition-all duration-300 border-0 shadow-lg relative overflow-hidden">
                {/* Step connector for mobile */}
                {index < steps.length - 1 && (
                  <div className="lg:hidden absolute -bottom-4 left-1/2 transform -translate-x-1/2">
                    <ArrowRight className="h-6 w-6 text-slate-300 rotate-90" />
                  </div>
                )}
                
                <CardHeader className="text-center">
                  {/* Step Number */}
                  <div className={`w-16 h-16 bg-gradient-to-r ${step.color} rounded-full flex items-center justify-center text-white font-bold text-lg mx-auto mb-4 group-hover:scale-110 transition-transform duration-300`}>
                    {step.number}
                  </div>
                  
                  {/* Icon */}
                  <div className={`w-12 h-12 bg-gradient-to-r ${step.color} rounded-lg flex items-center justify-center text-white mx-auto mb-4`}>
                    {step.icon}
                  </div>
                  
                  <CardTitle className="text-xl text-slate-900 mb-2">{step.title}</CardTitle>
                </CardHeader>
                
                <CardContent>
                  <CardDescription className="text-slate-600 leading-relaxed mb-4">
                    {step.description}
                  </CardDescription>
                  
                  {/* Key Points */}
                  <div className="space-y-2">
                    {step.details.map((detail, idx) => (
                      <div key={idx} className="flex items-center text-sm text-slate-600">
                        <CheckCircle className="h-4 w-4 text-green-500 mr-2 flex-shrink-0" />
                        <span>{detail}</span>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>

        {/* CTA Section */}
        <div className="mt-16 text-center">
          <div className="bg-slate-900 rounded-2xl p-8 lg:p-12 relative overflow-hidden">
            {/* Background decoration */}
            <div className="absolute inset-0">
              <div className="absolute top-0 left-1/4 w-32 h-32 bg-blue-500 rounded-full mix-blend-multiply filter blur-xl opacity-20 animate-pulse"></div>
              <div className="absolute bottom-0 right-1/4 w-32 h-32 bg-purple-500 rounded-full mix-blend-multiply filter blur-xl opacity-20 animate-pulse delay-1000"></div>
            </div>
            
            <div className="relative z-10">
              <BarChart3 className="h-12 w-12 text-blue-400 mx-auto mb-4" />
              <h3 className="text-3xl font-bold text-white mb-4">开始您的品牌分析</h3>
              <p className="text-slate-300 mb-8 max-w-2xl mx-auto text-lg">
                立即了解您的品牌在AI引擎中的表现，获得专业的分析报告和优化建议
              </p>
              <Button 
                onClick={onStartAnalysis}
                className="bg-gradient-to-r from-blue-500 to-cyan-500 hover:from-blue-600 hover:to-cyan-600 text-white px-8 py-3 text-lg font-semibold rounded-lg transition-all duration-200 transform hover:scale-105"
              >
                免费开始分析
                <ArrowRight className="ml-2 h-5 w-5" />
              </Button>
            </div>
          </div>
        </div>

        {/* Video Section */}
        <div className="mt-16">
          <Card className="overflow-hidden shadow-lg">
            <CardHeader className="text-center bg-slate-50">
              <CardTitle className="text-2xl text-slate-900">观看演示视频</CardTitle>
              <CardDescription className="text-slate-600">
                了解如何使用AI搜索分析工具 - 5分钟快速指南
              </CardDescription>
            </CardHeader>
            <CardContent className="p-0">
              <div className="aspect-video bg-slate-100 flex items-center justify-center">
                <div className="text-center">
                  <div className="w-20 h-20 bg-slate-800 rounded-full flex items-center justify-center mb-4 mx-auto cursor-pointer hover:bg-slate-700 transition-colors">
                    <div className="w-0 h-0 border-l-8 border-l-white border-t-6 border-t-transparent border-b-6 border-b-transparent ml-1"></div>
                  </div>
                  <p className="text-slate-600 font-medium">什么是AI搜索分析工具？</p>
                  <p className="text-sm text-slate-500">营销 • 5分钟</p>
                </div>
              </div>
            </CardContent>
          </Card>
        </div>
      </div>
    </section>
  );
};

export default HowItWorks;