import React, { useState, useEffect } from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from './ui/card';
import { Badge } from './ui/badge';
import { Button } from './ui/button';
import { Tabs, TabsContent, TabsList, TabsTrigger } from './ui/tabs';
import { Progress } from './ui/progress';
import { 
  Target, 
  Calendar,
  DollarSign,
  TrendingUp,
  CheckCircle,
  AlertTriangle,
  Users,
  Clock,
  BarChart3,
  ArrowLeft,
  Download,
  Star,
  Lightbulb,
  Shield,
  Zap
} from 'lucide-react';
import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const OptimizationPlan = ({ analysisId, onBack }) => {
  const [planData, setPlanData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [generating, setGenerating] = useState(false);
  const [activeTab, setActiveTab] = useState("overview");
  const [error, setError] = useState(null);

  useEffect(() => {
    if (analysisId) {
      generateOptimizationPlan();
    }
  }, [analysisId]);

  const generateOptimizationPlan = async () => {
    setGenerating(true);
    setError(null);
    try {
      const response = await axios.post(`${API}/generate-optimization-plan/${analysisId}`, {}, {
        timeout: 120000, // 2 minutes timeout
        headers: {
          'Content-Type': 'application/json',
        }
      });
      
      if (response.data.success) {
        setPlanData(response.data.data);
      } else {
        setError("优化方案生成失败，请稍后重试");
      }
    } catch (error) {
      console.error("生成优化方案失败:", error);
      
      let errorMessage = "生成优化方案时发生错误，请稍后重试";
      
      if (error.code === 'ECONNABORTED') {
        errorMessage = "请求超时，请检查网络连接后重试";
      } else if (error.code === 'ERR_NETWORK') {
        errorMessage = "网络连接错误，请检查网络设置";
      } else if (error.response?.data?.detail) {
        errorMessage = error.response.data.detail;
      }
      
      setError(errorMessage);
    } finally {
      setGenerating(false);
      setLoading(false);
    }
  };

  const getPriorityColor = (priority) => {
    switch(priority) {
      case "高": return "bg-red-100 text-red-800 border-red-200";
      case "中": return "bg-yellow-100 text-yellow-800 border-yellow-200";
      case "低": return "bg-green-100 text-green-800 border-green-200";
      default: return "bg-gray-100 text-gray-800 border-gray-200";
    }
  };

  const getTimelineIcon = (timeline) => {
    switch(timeline) {
      case "立即执行": return <Zap className="h-4 w-4 text-red-500" />;
      case "1-3个月": return <Calendar className="h-4 w-4 text-orange-500" />;
      case "3-6个月": return <Clock className="h-4 w-4 text-blue-500" />;
      case "6-12个月": return <Target className="h-4 w-4 text-green-500" />;
      default: return <Calendar className="h-4 w-4 text-gray-500" />;
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50 py-12">
        <div className="container mx-auto px-6">
          <div className="flex items-center justify-center min-h-[500px]">
            <div className="text-center">
              <div className="animate-spin rounded-full h-12 w-12 border-4 border-blue-500 border-t-transparent mx-auto mb-4"></div>
              <h2 className="text-2xl font-bold text-slate-900 mb-2">
                {generating ? "正在生成优化方案..." : "加载中..."}
              </h2>
              <p className="text-slate-600">
                {generating ? "AI正在深度分析您的品牌数据，制定专业的优化策略，请稍候..." : "请稍候"}
              </p>
            </div>
          </div>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50 py-12">
        <div className="container mx-auto px-6">
          <div className="flex items-center justify-center min-h-[500px]">
            <div className="text-center max-w-md">
              <AlertTriangle className="h-16 w-16 text-red-500 mx-auto mb-4" />
              <h2 className="text-2xl font-bold text-slate-900 mb-4">优化方案生成失败</h2>
              <p className="text-slate-600 mb-6">{error}</p>
              <div className="flex gap-4 justify-center">
                <Button onClick={generateOptimizationPlan} className="bg-blue-500 text-white">
                  重新生成
                </Button>
                <Button onClick={onBack} variant="outline">
                  返回分析结果
                </Button>
              </div>
            </div>
          </div>
        </div>
      </div>
    );
  }

  if (!planData) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50 py-12">
        <div className="container mx-auto px-6">
          <div className="flex items-center justify-center min-h-[500px]">
            <div className="text-center">
              <AlertTriangle className="h-16 w-16 text-yellow-500 mx-auto mb-4" />
              <h2 className="text-2xl font-bold text-slate-900 mb-4">暂无优化方案数据</h2>
              <Button onClick={onBack}>返回分析结果</Button>
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50 py-12">
      <div className="container mx-auto px-6">
        {/* Header */}
        <div className="mb-8">
          <div className="flex items-center justify-between mb-6">
            <Button
              onClick={onBack}
              variant="outline"
              className="flex items-center"
            >
              <ArrowLeft className="h-4 w-4 mr-2" />
              返回分析结果
            </Button>
            <Button className="bg-gradient-to-r from-blue-500 to-cyan-500 text-white">
              <Download className="h-4 w-4 mr-2" />
              下载优化方案
            </Button>
          </div>
          
          <div className="text-center">
            <h1 className="text-4xl font-bold text-slate-900 mb-4">
              <Lightbulb className="h-8 w-8 text-yellow-500 inline-block mr-3" />
              AI引擎优化策略方案
            </h1>
            <p className="text-xl text-slate-600 mb-2">{planData.companyName} 专属优化策略</p>
            <p className="text-slate-500">基于深度AI分析，为您制定全方位品牌提升计划</p>
          </div>
        </div>

        {/* Executive Summary */}
        <Card className="mb-8 border-0 shadow-xl">
          <CardHeader className="bg-gradient-to-r from-blue-500 to-cyan-500 text-white rounded-t-lg">
            <CardTitle className="flex items-center">
              <BarChart3 className="h-6 w-6 mr-3" />
              执行摘要
            </CardTitle>
          </CardHeader>
          <CardContent className="p-6">
            <p className="text-lg text-slate-700 leading-relaxed mb-6">
              {planData.analysisSummary}
            </p>
            
            <div className="grid lg:grid-cols-2 gap-6">
              <div>
                <h4 className="font-semibold text-slate-900 mb-3 flex items-center">
                  <AlertTriangle className="h-5 w-5 text-red-500 mr-2" />
                  当前挑战
                </h4>
                <div className="space-y-2">
                  {(planData.currentChallenges || []).map((challenge, index) => (
                    <div key={index} className="flex items-start p-3 bg-red-50 rounded-lg">
                      <div className="w-2 h-2 bg-red-500 rounded-full mt-2 mr-3 flex-shrink-0"></div>
                      <span className="text-sm text-red-800">{challenge}</span>
                    </div>
                  ))}
                </div>
              </div>
              
              <div>
                <h4 className="font-semibold text-slate-900 mb-3 flex items-center">
                  <Star className="h-5 w-5 text-green-500 mr-2" />
                  机会点
                </h4>
                <div className="space-y-2">
                  {(planData.opportunities || []).map((opportunity, index) => (
                    <div key={index} className="flex items-start p-3 bg-green-50 rounded-lg">
                      <div className="w-2 h-2 bg-green-500 rounded-full mt-2 mr-3 flex-shrink-0"></div>
                      <span className="text-sm text-green-800">{opportunity}</span>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Detailed Plan Tabs */}
        <Tabs value={activeTab} onValueChange={setActiveTab} className="space-y-6">
          <TabsList className="grid w-full grid-cols-5 bg-white shadow-lg rounded-lg p-1">
            <TabsTrigger value="overview" className="flex items-center space-x-2">
              <Target className="h-4 w-4" />
              <span>策略概览</span>
            </TabsTrigger>
            <TabsTrigger value="strategies" className="flex items-center space-x-2">
              <Lightbulb className="h-4 w-4" />
              <span>详细策略</span>
            </TabsTrigger>
            <TabsTrigger value="timeline" className="flex items-center space-x-2">
              <Calendar className="h-4 w-4" />
              <span>时间规划</span>
            </TabsTrigger>
            <TabsTrigger value="metrics" className="flex items-center space-x-2">
              <TrendingUp className="h-4 w-4" />
              <span>成功指标</span>
            </TabsTrigger>
            <TabsTrigger value="budget" className="flex items-center space-x-2">
              <DollarSign className="h-4 w-4" />
              <span>预算风险</span>
            </TabsTrigger>
          </TabsList>

          {/* 策略概览 */}
          <TabsContent value="overview" className="space-y-6">
            <div className="grid lg:grid-cols-3 gap-6">
              {(planData.strategies || []).map((strategy, index) => (
                <Card key={index} className="hover:shadow-lg transition-shadow duration-200">
                  <CardHeader>
                    <div className="flex justify-between items-start mb-2">
                      <CardTitle className="text-lg">{strategy.title}</CardTitle>
                      <Badge className={`${getPriorityColor(strategy.priority)} border`}>
                        {strategy.priority}优先级
                      </Badge>
                    </div>
                    <div className="flex items-center text-sm text-slate-600">
                      {getTimelineIcon(strategy.timeline)}
                      <span className="ml-2">{strategy.timeline}</span>
                    </div>
                  </CardHeader>
                  <CardContent>
                    <CardDescription className="text-slate-600 leading-relaxed mb-4">
                      {strategy.description}
                    </CardDescription>
                    <div className="space-y-3">
                      <div>
                        <p className="text-sm font-medium text-slate-700 mb-1">预期影响：</p>
                        <p className="text-sm text-green-600 bg-green-50 p-2 rounded">
                          {strategy.expectedImpact}
                        </p>
                      </div>
                      <div>
                        <p className="text-sm font-medium text-slate-700 mb-1">关键KPI：</p>
                        <div className="flex flex-wrap gap-1">
                          {(strategy.kpis || []).map((kpi, kpiIndex) => (
                            <Badge key={kpiIndex} variant="secondary" className="text-xs">
                              {kpi}
                            </Badge>
                          ))}
                        </div>
                      </div>
                    </div>
                  </CardContent>
                </Card>
              ))}
            </div>
          </TabsContent>

          {/* 详细策略 */}
          <TabsContent value="strategies" className="space-y-6">
            {(planData.strategies || []).map((strategy, index) => (
              <Card key={index} className="shadow-lg">
                <CardHeader>
                  <div className="flex justify-between items-start">
                    <div>
                      <CardTitle className="text-xl flex items-center">
                        <span className="w-8 h-8 bg-blue-500 text-white rounded-full flex items-center justify-center text-sm font-bold mr-3">
                          {index + 1}
                        </span>
                        {strategy.title}
                      </CardTitle>
                      <CardDescription className="mt-2 text-slate-600">
                        {strategy.description}
                      </CardDescription>
                    </div>
                    <Badge className={`${getPriorityColor(strategy.priority)} border`}>
                      {strategy.priority}优先级
                    </Badge>
                  </div>
                </CardHeader>
                <CardContent className="space-y-6">
                  <div className="grid md:grid-cols-2 gap-6">
                    <div>
                      <h4 className="font-semibold text-slate-900 mb-3 flex items-center">
                        <Users className="h-5 w-5 text-blue-500 mr-2" />
                        所需资源
                      </h4>
                      <div className="space-y-2">
                        {(strategy.resourcesNeeded || []).map((resource, resourceIndex) => (
                          <div key={resourceIndex} className="flex items-center p-2 bg-blue-50 rounded">
                            <CheckCircle className="h-4 w-4 text-blue-500 mr-2" />
                            <span className="text-sm text-blue-800">{resource}</span>
                          </div>
                        ))}
                      </div>
                    </div>
                    
                    <div>
                      <h4 className="font-semibold text-slate-900 mb-3 flex items-center">
                        <Clock className="h-5 w-5 text-orange-500 mr-2" />
                        执行时间线
                      </h4>
                      <div className="p-4 bg-orange-50 rounded-lg">
                        <div className="flex items-center mb-2">
                          {getTimelineIcon(strategy.timeline)}
                          <span className="ml-2 font-medium text-orange-800">{strategy.timeline}</span>
                        </div>
                        <p className="text-sm text-orange-700">
                          {strategy.expectedImpact}
                        </p>
                      </div>
                    </div>
                  </div>
                  
                  <div>
                    <h4 className="font-semibold text-slate-900 mb-3 flex items-center">
                      <CheckCircle className="h-5 w-5 text-green-500 mr-2" />
                      具体行动步骤
                    </h4>
                    <div className="space-y-3">
                      {(strategy.actionSteps || []).map((step, stepIndex) => (
                        <div key={stepIndex} className="flex items-start p-3 bg-slate-50 rounded-lg">
                          <div className="w-6 h-6 bg-green-500 text-white rounded-full flex items-center justify-center text-xs font-bold mr-3 mt-0.5">
                            {stepIndex + 1}
                          </div>
                          <span className="text-slate-700">{step}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                </CardContent>
              </Card>
            ))}
          </TabsContent>

          {/* 时间规划 */}
          <TabsContent value="timeline" className="space-y-6">
            <Card className="shadow-lg">
              <CardHeader>
                <CardTitle className="flex items-center">
                  <Calendar className="h-6 w-6 mr-3 text-blue-500" />
                  季度里程碑规划
                </CardTitle>
                <CardDescription>
                  按季度分解的具体执行计划和关键节点
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6">
                  {Object.entries(planData.quarterlyMilestones || {}).map(([quarter, milestones]) => (
                    <div key={quarter} className="space-y-4">
                      <div className="text-center">
                        <div className="w-12 h-12 bg-gradient-to-r from-blue-500 to-cyan-500 text-white rounded-full flex items-center justify-center font-bold mx-auto mb-2">
                          {quarter}
                        </div>
                        <h3 className="font-semibold text-slate-900">{quarter}季度</h3>
                      </div>
                      <div className="space-y-2">
                        {(milestones || []).map((milestone, index) => (
                          <div key={index} className="p-3 bg-slate-50 rounded-lg">
                            <div className="flex items-start">
                              <CheckCircle className="h-4 w-4 text-green-500 mr-2 mt-0.5 flex-shrink-0" />
                              <span className="text-sm text-slate-700">{milestone}</span>
                            </div>
                          </div>
                        ))}
                      </div>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>
          </TabsContent>

          {/* 成功指标 */}
          <TabsContent value="metrics" className="space-y-6">
            <Card className="shadow-lg">
              <CardHeader>
                <CardTitle className="flex items-center">
                  <TrendingUp className="h-6 w-6 mr-3 text-green-500" />
                  成功评估指标
                </CardTitle>
                <CardDescription>
                  用于衡量优化方案执行效果的关键指标
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="grid md:grid-cols-2 gap-6">
                  <div className="space-y-4">
                    {(planData.successMetrics || []).map((metric, index) => (
                      <div key={index} className="flex items-center p-4 bg-green-50 rounded-lg border border-green-200">
                        <div className="w-8 h-8 bg-green-500 text-white rounded-full flex items-center justify-center text-sm font-bold mr-4">
                          {index + 1}
                        </div>
                        <div>
                          <p className="font-medium text-green-800">{metric}</p>
                        </div>
                      </div>
                    ))}
                  </div>
                  
                  <div className="p-6 bg-gradient-to-br from-blue-50 to-cyan-50 rounded-lg">
                    <h4 className="font-semibold text-slate-900 mb-4">预期改善效果</h4>
                    <div className="space-y-4">
                      <div>
                        <div className="flex justify-between items-center mb-2">
                          <span className="text-sm font-medium text-slate-700">AI整体评分</span>
                          <span className="text-sm font-bold text-blue-600">+15-20分</span>
                        </div>
                        <Progress value={75} className="h-2" />
                      </div>
                      <div>
                        <div className="flex justify-between items-center mb-2">
                          <span className="text-sm font-medium text-slate-700">品牌情感评分</span>
                          <span className="text-sm font-bold text-green-600">+0.5-0.8分</span>
                        </div>
                        <Progress value={60} className="h-2" />
                      </div>
                      <div>
                        <div className="flex justify-between items-center mb-2">
                          <span className="text-sm font-medium text-slate-700">声量份额</span>
                          <span className="text-sm font-bold text-purple-600">+10-15%</span>
                        </div>
                        <Progress value={80} className="h-2" />
                      </div>
                    </div>
                  </div>
                </div>
              </CardContent>
            </Card>
          </TabsContent>

          {/* 预算风险 */}
          <TabsContent value="budget" className="space-y-6">
            <div className="grid lg:grid-cols-2 gap-6">
              <Card className="shadow-lg">
                <CardHeader>
                  <CardTitle className="flex items-center">
                    <DollarSign className="h-6 w-6 mr-3 text-green-500" />
                    预算建议
                  </CardTitle>
                  <CardDescription>
                    各项优化策略的预算分配建议
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-3">
                    {(planData.budgetConsiderations || []).map((budget, index) => (
                      <div key={index} className="p-3 bg-green-50 rounded-lg border-l-4 border-green-500">
                        <p className="text-sm text-green-800">{budget}</p>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
              
              <Card className="shadow-lg">
                <CardHeader>
                  <CardTitle className="flex items-center">
                    <Shield className="h-6 w-6 mr-3 text-red-500" />
                    风险缓解措施
                  </CardTitle>
                  <CardDescription>
                    潜在风险识别和应对策略
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-3">
                    {(planData.riskMitigation || []).map((risk, index) => (
                      <div key={index} className="p-3 bg-red-50 rounded-lg border-l-4 border-red-500">
                        <p className="text-sm text-red-800">{risk}</p>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            </div>
          </TabsContent>
        </Tabs>

        {/* Call to Action */}
        <Card className="mt-12 bg-gradient-to-r from-slate-900 to-blue-900 text-white shadow-2xl">
          <CardContent className="text-center p-8">
            <Target className="h-12 w-12 mx-auto mb-4 text-blue-300" />
            <h3 className="text-2xl font-bold mb-4">开始执行优化策略</h3>
            <p className="text-blue-100 mb-6 max-w-2xl mx-auto">
              基于AI深度分析的专业优化方案已为您准备就绪。
              现在是提升品牌AI表现、获得竞争优势的最佳时机。
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Button className="bg-gradient-to-r from-blue-500 to-cyan-500 hover:from-blue-600 hover:to-cyan-600">
                <Download className="mr-2 h-5 w-5" />
                下载完整方案PDF
              </Button>
              <Button variant="outline" className="border-white text-white hover:bg-white hover:text-slate-900">
                <Users className="mr-2 h-5 w-5" />
                联系专家咨询
              </Button>
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
};

export default OptimizationPlan;