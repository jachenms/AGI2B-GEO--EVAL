import React, { useState } from 'react';
import { Button } from './ui/button';
import { Input } from './ui/input';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from './ui/select';
import { Tooltip, TooltipContent, TooltipProvider, TooltipTrigger } from './ui/tooltip';
import { Info, Search, BarChart3, TrendingUp } from 'lucide-react';
import { industryCategories, locationOptions } from '../data/mockData';

const Hero = ({ onAnalyze, isAnalyzing }) => {
  const [formData, setFormData] = useState({
    companyName: '',
    location: '',
    products: '',
    industry: ''
  });

  const handleInputChange = (field, value) => {
    setFormData(prev => ({
      ...prev,
      [field]: value
    }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (formData.companyName && formData.location && formData.products && formData.industry) {
      onAnalyze(formData);
    }
  };

  const isFormValid = formData.companyName && formData.location && formData.products && formData.industry;

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-blue-900 to-slate-800 relative overflow-hidden">
      {/* Background decorative elements */}
      <div className="absolute inset-0">
        <div className="absolute top-20 left-10 w-72 h-72 bg-blue-500 rounded-full mix-blend-multiply filter blur-xl opacity-20 animate-pulse"></div>
        <div className="absolute top-40 right-10 w-72 h-72 bg-purple-500 rounded-full mix-blend-multiply filter blur-xl opacity-20 animate-pulse delay-1000"></div>
        <div className="absolute -top-40 left-1/2 w-72 h-72 bg-cyan-500 rounded-full mix-blend-multiply filter blur-xl opacity-20 animate-pulse delay-2000"></div>
      </div>

      {/* Header */}
      <header className="relative z-10 bg-slate-800/50 backdrop-blur-sm border-b border-slate-700">
        <div className="container mx-auto px-6 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <div className="w-8 h-8 bg-gradient-to-r from-blue-500 to-cyan-500 rounded-lg flex items-center justify-center">
                <BarChart3 className="h-5 w-5 text-white" />
              </div>
              <span className="text-xl font-bold text-white">AGI2B 品牌AI分析专家</span>
            </div>
            <nav className="flex items-center space-x-6">
              <a href="#features" className="text-slate-300 hover:text-white transition-colors">功能特点</a>
              <a href="#how-it-works" className="text-slate-300 hover:text-white transition-colors">使用方法</a>
              <a href="#faq" className="text-slate-300 hover:text-white transition-colors">常见问题</a>
            </nav>
          </div>
        </div>
      </header>

      {/* Hero Content */}
      <div className="relative z-10 container mx-auto px-6 py-16">
        <div className="grid lg:grid-cols-2 gap-12 items-center">
          {/* Left Column - Content */}
          <div className="space-y-8">
            <div className="space-y-6">
              <h1 className="text-5xl lg:text-6xl font-bold text-white leading-tight">
                AGI2B 品牌AI
                <span className="bg-gradient-to-r from-blue-400 to-cyan-400 bg-clip-text text-transparent">
                  分析专家
                </span>
              </h1>
              <p className="text-xl text-slate-300 leading-relaxed">
                揭示您的品牌在ChatGPT、Perplexity和Gemini等领先AI引擎中的表现。
                获得详细的竞争分析、品牌情感评分和战略建议，优化您品牌的AI可见性。
              </p>
            </div>

            {/* Feature highlights */}
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
              <div className="bg-slate-800/50 backdrop-blur-sm rounded-lg p-4 border border-slate-700">
                <Search className="h-8 w-8 text-blue-400 mb-2" />
                <h3 className="font-semibold text-white mb-1">AI搜索分析</h3>
                <p className="text-sm text-slate-400">分析品牌在AI搜索结果中的表现</p>
              </div>
              <div className="bg-slate-800/50 backdrop-blur-sm rounded-lg p-4 border border-slate-700">
                <TrendingUp className="h-8 w-8 text-green-400 mb-2" />
                <h3 className="font-semibold text-white mb-1">竞争对比</h3>
                <p className="text-sm text-slate-400">了解您在竞争对手中的位置</p>
              </div>
              <div className="bg-slate-800/50 backdrop-blur-sm rounded-lg p-4 border border-slate-700">
                <BarChart3 className="h-8 w-8 text-purple-400 mb-2" />
                <h3 className="font-semibold text-white mb-1">专业报告</h3>
                <p className="text-sm text-slate-400">生成详细的品牌分析PDF报告</p>
              </div>
            </div>
          </div>

          {/* Right Column - Form */}
          <div className="bg-slate-800/80 backdrop-blur-sm rounded-2xl p-8 border border-slate-700 shadow-2xl">
            <div className="mb-6">
              <h2 className="text-2xl font-bold text-white mb-2">输入要分析的品牌详情</h2>
              <p className="text-slate-400">填写以下信息开始您的品牌AI分析</p>
            </div>

            <form onSubmit={handleSubmit} className="space-y-6">
              {/* Company Name */}
              <div className="space-y-2">
                <label className="text-sm font-medium text-white">公司名称</label>
                <Input
                  value={formData.companyName}
                  onChange={(e) => handleInputChange('companyName', e.target.value)}
                  placeholder="例如：华为技术"
                  className="bg-slate-700/50 border-slate-600 text-white placeholder-slate-400 focus:border-blue-400"
                />
              </div>

              {/* Location */}
              <div className="space-y-2">
                <div className="flex items-center space-x-2">
                  <label className="text-sm font-medium text-white">地理位置</label>
                  <TooltipProvider>
                    <Tooltip>
                      <TooltipTrigger>
                        <Info className="h-4 w-4 text-slate-400" />
                      </TooltipTrigger>
                      <TooltipContent>
                        <p>考虑最能描述您业务或市场覆盖范围的位置或地理区域</p>
                      </TooltipContent>
                    </Tooltip>
                  </TooltipProvider>
                </div>
                <Select onValueChange={(value) => handleInputChange('location', value)}>
                  <SelectTrigger className="bg-slate-700/50 border-slate-600 text-white">
                    <SelectValue placeholder="选择地理位置" />
                  </SelectTrigger>
                  <SelectContent className="bg-slate-700 border-slate-600">
                    {locationOptions.map((location) => (
                      <SelectItem key={location} value={location} className="text-white hover:bg-slate-600">
                        {location}
                      </SelectItem>
                    ))}
                  </SelectContent>
                </Select>
              </div>

              {/* Products/Services */}
              <div className="space-y-2">
                <div className="flex items-center space-x-2">
                  <label className="text-sm font-medium text-white">产品或服务</label>
                  <TooltipProvider>
                    <Tooltip>
                      <TooltipTrigger>
                        <Info className="h-4 w-4 text-slate-400" />
                      </TooltipTrigger>
                      <TooltipContent>
                        <p>具体描述您的产品或服务，就像您的客户会描述的那样</p>
                      </TooltipContent>
                    </Tooltip>
                  </TooltipProvider>
                </div>
                <Input
                  value={formData.products}
                  onChange={(e) => handleInputChange('products', e.target.value)}
                  placeholder="例如：智能手机、5G设备、云计算服务"
                  className="bg-slate-700/50 border-slate-600 text-white placeholder-slate-400 focus:border-blue-400"
                />
              </div>

              {/* Industry */}
              <div className="space-y-2">
                <div className="flex items-center space-x-2">
                  <label className="text-sm font-medium text-white">行业</label>
                  <TooltipProvider>
                    <Tooltip>
                      <TooltipTrigger>
                        <Info className="h-4 w-4 text-slate-400" />
                      </TooltipTrigger>
                      <TooltipContent>
                        <p>选择最符合品牌核心业务活动的行业</p>
                      </TooltipContent>
                    </Tooltip>
                  </TooltipProvider>
                </div>
                <Select onValueChange={(value) => handleInputChange('industry', value)}>
                  <SelectTrigger className="bg-slate-700/50 border-slate-600 text-white">
                    <SelectValue placeholder="选择行业类别" />
                  </SelectTrigger>
                  <SelectContent className="bg-slate-700 border-slate-600">
                    {industryCategories.map((industry) => (
                      <SelectItem key={industry} value={industry} className="text-white hover:bg-slate-600">
                        {industry}
                      </SelectItem>
                    ))}
                  </SelectContent>
                </Select>
              </div>

              {/* Submit Button */}
              <Button
                type="submit"
                disabled={!isFormValid || isAnalyzing}
                className="w-full bg-gradient-to-r from-blue-500 to-cyan-500 hover:from-blue-600 hover:to-cyan-600 text-white font-semibold py-3 rounded-lg transition-all duration-200 transform hover:scale-105 disabled:opacity-50 disabled:cursor-not-allowed disabled:transform-none"
              >
                {isAnalyzing ? (
                  <div className="flex items-center justify-center">
                    <div className="animate-spin rounded-full h-4 w-4 border-2 border-white border-t-transparent mr-2"></div>
                    AI分析进行中...
                  </div>
                ) : (
                  "开始品牌分析"
                )}
              </Button>
            </form>

            {/* Powered by */}
            <div className="mt-6 pt-6 border-t border-slate-700">
              <p className="text-xs text-slate-400 mb-3 font-medium">技术支持</p>
              <div className="flex items-center justify-center space-x-6">
                <div className="flex items-center space-x-2 text-slate-400">
                  <div className="w-6 h-6 bg-green-500 rounded flex items-center justify-center text-xs">G</div>
                  <span className="text-xs">OpenAI</span>
                </div>
                <div className="flex items-center space-x-2 text-slate-400">
                  <div className="w-6 h-6 bg-blue-500 rounded flex items-center justify-center text-xs">P</div>
                  <span className="text-xs">Perplexity</span>
                </div>
                <div className="flex items-center space-x-2 text-slate-400">
                  <div className="w-6 h-6 bg-purple-500 rounded flex items-center justify-center text-xs">G</div>
                  <span className="text-xs">Gemini</span>
                </div>
              </div>
            </div>

            {/* Disclaimer */}
            <p className="mt-4 text-xs text-slate-500 leading-relaxed">
              此页面受AGI2B品牌AI分析专家使用条款管辖。这些建议由AI工具生成，未经人工审查，
              结果不保证准确性，不能替代专业建议。
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Hero;