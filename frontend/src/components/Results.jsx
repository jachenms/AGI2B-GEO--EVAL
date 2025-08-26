import React, { useState } from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from './ui/card';
import { Badge } from './ui/badge';
import { Button } from './ui/button';
import { Progress } from './ui/progress';
import { Tabs, TabsContent, TabsList, TabsTrigger } from './ui/tabs';
import { 
  TrendingUp, 
  Users, 
  Target, 
  FileText, 
  Download, 
  Share2,
  BarChart3,
  ThumbsUp,
  Eye,
  Award,
  AlertCircle,
  CheckCircle,
  ArrowRight,
  Network
} from 'lucide-react';
import { mockAnalysisResults, mockCompetitors } from '../data/mockData';
import KnowledgeGraph from './KnowledgeGraph';

const Results = ({ analysisData, onNewAnalysis, onDownloadReport, onOptimizationPlan }) => {
  const [activeTab, setActiveTab] = useState("overview");
  
  if (!analysisData) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50 py-12 flex items-center justify-center">
        <div className="text-center">
          <h2 className="text-2xl font-bold text-slate-900 mb-4">没有分析数据</h2>
          <Button onClick={onNewAnalysis}>返回分析页面</Button>
        </div>
      </div>
    );
  }
  
  const getScoreColor = (score) => {
    if (score >= 80) return "text-green-600";
    if (score >= 60) return "text-yellow-600";
    return "text-red-600";
  };

  const getPositionBadgeColor = (position) => {
    switch(position) {
      case "领导者": return "bg-green-100 text-green-800";
      case "挑战者": return "bg-yellow-100 text-yellow-800";
      case "利基玩家": return "bg-blue-100 text-blue-800";
      default: return "bg-gray-100 text-gray-800";
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50 py-12">
      <div className="container mx-auto px-6">
        {/* Header */}
        <div className="text-center mb-12">
          <div className="flex items-center justify-center mb-4">
            <Award className="h-8 w-8 text-blue-600 mr-3" />
            <h1 className="text-4xl font-bold text-slate-900">品牌分析报告</h1>
          </div>
          <p className="text-xl text-slate-600 mb-6">
            {analysisData.companyName} 的AI引擎优化分析结果
          </p>
          <div className="flex justify-center items-center space-x-4">
            <Button onClick={onNewAnalysis} variant="outline" className="flex items-center">
              <BarChart3 className="h-4 w-4 mr-2" />
              分析新品牌
            </Button>
            <Button onClick={onDownloadReport} className="bg-gradient-to-r from-blue-500 to-cyan-500 text-white flex items-center">
              <Download className="h-4 w-4 mr-2" />
              下载完整报告
            </Button>
            <Button variant="outline" className="flex items-center">
              <Share2 className="h-4 w-4 mr-2" />
              分享报告
            </Button>
          </div>
        </div>

        {/* Overall Score Card */}
        <Card className="mb-8 border-0 shadow-xl bg-gradient-to-r from-blue-500 to-cyan-500 text-white">
          <CardHeader className="text-center">
            <CardTitle className="text-3xl font-bold mb-2">整体AI表现评分</CardTitle>
            <div className="text-6xl font-bold mb-4">{analysisData.overallScore}</div>
            <Badge className="bg-white/20 text-white hover:bg-white/30 text-lg px-4 py-2">
              品牌原型：{analysisData.brandArchetype}
            </Badge>
          </CardHeader>
          <CardContent>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6 text-center">
              <div>
                <Eye className="h-8 w-8 mx-auto mb-2 text-blue-200" />
                <div className="text-2xl font-bold">{analysisData.shareOfVoice}%</div>
                <div className="text-blue-100">声量份额</div>
              </div>
              <div>
                <Target className="h-8 w-8 mx-auto mb-2 text-blue-200" />
                <Badge className={`${getPositionBadgeColor(analysisData.competitivePosition)} text-lg px-3 py-1`}>
                  {analysisData.competitivePosition}
                </Badge>
                <div className="text-blue-100 mt-1">竞争地位</div>
              </div>
              <div>
                <ThumbsUp className="h-8 w-8 mx-auto mb-2 text-blue-200" />
                <div className="text-2xl font-bold">{analysisData.sentiment.score}/5.0</div>
                <div className="text-blue-100">情感评分</div>
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Detailed Analysis Tabs */}
        <Tabs value={activeTab} onValueChange={setActiveTab} className="space-y-6">
          <TabsList className="grid w-full grid-cols-5 bg-white shadow-lg rounded-lg p-1">
            <TabsTrigger value="overview" className="flex items-center space-x-2">
              <BarChart3 className="h-4 w-4" />
              <span>总览</span>
            </TabsTrigger>
            <TabsTrigger value="sentiment" className="flex items-center space-x-2">
              <ThumbsUp className="h-4 w-4" />
              <span>情感分析</span>
            </TabsTrigger>
            <TabsTrigger value="competition" className="flex items-center space-x-2">
              <Users className="h-4 w-4" />
              <span>竞争分析</span>
            </TabsTrigger>
            <TabsTrigger value="knowledge-graph" className="flex items-center space-x-2">
              <Network className="h-4 w-4" />
              <span>知识图谱</span>
            </TabsTrigger>
            <TabsTrigger value="recommendations" className="flex items-center space-x-2">
              <Target className="h-4 w-4" />
              <span>优化建议</span>
            </TabsTrigger>
          </TabsList>

          {/* Overview Tab */}
          <TabsContent value="overview" className="space-y-6">
            <div className="grid lg:grid-cols-2 gap-6">
              {/* Narrative Themes */}
              <Card className="shadow-lg">
                <CardHeader>
                  <CardTitle className="flex items-center">
                    <FileText className="h-5 w-5 mr-2 text-blue-600" />
                    叙事主题分析
                  </CardTitle>
                  <CardDescription>AI引擎与您品牌关联的关键主题</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-3">
                    {(analysisData.narrativeThemes || []).map((theme, index) => (
                      <div key={index} className="flex items-center p-3 bg-slate-50 rounded-lg">
                        <div className="w-2 h-2 bg-blue-500 rounded-full mr-3"></div>
                        <span className="font-medium text-slate-700">{theme}</span>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>

              {/* Current Strengths */}
              <Card className="shadow-lg">
                <CardHeader>
                  <CardTitle className="flex items-center">
                    <CheckCircle className="h-5 w-5 mr-2 text-green-600" />
                    品牌优势
                  </CardTitle>
                  <CardDescription>当前在AI搜索中的表现亮点</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-3">
                    {(analysisData.strengths || []).map((strength, index) => (
                      <div key={index} className="flex items-center p-3 bg-green-50 rounded-lg">
                        <CheckCircle className="h-4 w-4 text-green-500 mr-3 flex-shrink-0" />
                        <span className="text-slate-700">{strength}</span>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            </div>
          </TabsContent>

          {/* Sentiment Analysis Tab */}
          <TabsContent value="sentiment" className="space-y-6">
            <div className="grid lg:grid-cols-2 gap-6">
              <Card className="shadow-lg">
                <CardHeader>
                  <CardTitle>AI引擎情感分布</CardTitle>
                  <CardDescription>不同AI平台对品牌的情感评价</CardDescription>
                </CardHeader>
                <CardContent className="space-y-4">
                  {Object.entries(analysisData.sentiment?.breakdown || {}).map(([engine, score]) => (
                    <div key={engine}>
                      <div className="flex justify-between items-center mb-2">
                        <span className="font-medium">{engine}</span>
                        <span className="text-sm font-medium">{score}/5.0</span>
                      </div>
                      <Progress value={(score / 5) * 100} className="h-3" />
                    </div>
                  ))}
                </CardContent>
              </Card>

              <Card className="shadow-lg">
                <CardHeader>
                  <CardTitle>情感趋势分析</CardTitle>
                  <CardDescription>品牌情感表现的关键洞察</CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-4">
                    <div className="p-4 bg-green-50 rounded-lg">
                      <div className="flex items-center mb-2">
                        <ThumbsUp className="h-5 w-5 text-green-600 mr-2" />
                        <span className="font-semibold text-green-800">总体情感：{analysisData.sentiment.overall}</span>
                      </div>
                      <p className="text-sm text-green-700">
                        您的品牌在AI引擎中获得了{analysisData.sentiment.overall}的情感评价，表现良好。
                      </p>
                    </div>
                    <div className="grid grid-cols-3 gap-3 text-center">
                      <div className="p-3 bg-slate-50 rounded-lg">
                        <div className="font-semibold text-slate-900">85%</div>
                        <div className="text-xs text-slate-600">积极提及</div>
                      </div>
                      <div className="p-3 bg-slate-50 rounded-lg">
                        <div className="font-semibold text-slate-900">12%</div>
                        <div className="text-xs text-slate-600">中性提及</div>
                      </div>
                      <div className="p-3 bg-slate-50 rounded-lg">
                        <div className="font-semibold text-slate-900">3%</div>
                        <div className="text-xs text-slate-600">负面提及</div>
                      </div>
                    </div>
                  </div>
                </CardContent>
              </Card>
            </div>
          </TabsContent>

          {/* Competition Analysis Tab */}
          <TabsContent value="competition" className="space-y-6">
            <Card className="shadow-lg">
              <CardHeader>
                <CardTitle className="flex items-center">
                  <Users className="h-5 w-5 mr-2 text-blue-600" />
                  竞争对手表现对比
                </CardTitle>
                <CardDescription>您的品牌在同行业中的相对表现</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  {(analysisData.competitors || []).map((competitor, index) => (
                    <div key={index} className="flex items-center justify-between p-4 bg-slate-50 rounded-lg">
                      <div className="flex items-center space-x-3">
                        <div className={`w-8 h-8 rounded-full flex items-center justify-center text-white text-sm font-bold ${
                          index === 0 ? 'bg-yellow-500' : 
                          index === 1 ? 'bg-gray-400' : 
                          index === 2 ? 'bg-orange-500' : 'bg-slate-400'
                        }`}>
                          {index + 1}
                        </div>
                        <div>
                          <div className="font-semibold text-slate-900">{competitor.name}</div>
                          <Badge className={`${getPositionBadgeColor(competitor.position)} text-xs`}>
                            {competitor.position}
                          </Badge>
                        </div>
                      </div>
                      <div className="text-right">
                        <div className={`text-lg font-bold ${getScoreColor(competitor.score)}`}>
                          {competitor.score}
                        </div>
                        <Progress value={competitor.score} className="w-24 h-2 mt-1" />
                      </div>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>
          </TabsContent>

          {/* Knowledge Graph Tab */}
          <TabsContent value="knowledge-graph" className="space-y-6">
            <KnowledgeGraph 
              analysisId={analysisData.id} 
              companyName={analysisData.companyName}
            />
          </TabsContent>

          {/* Recommendations Tab */}
          <TabsContent value="recommendations" className="space-y-6">
            <Card className="shadow-lg">
              <CardHeader>
                <CardTitle className="flex items-center">
                  <Target className="h-5 w-5 mr-2 text-blue-600" />
                  优化建议
                </CardTitle>
                <CardDescription>提升AI引擎表现的具体行动建议</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  {(analysisData.improvements || []).map((improvement, index) => (
                    <div key={index} className="flex items-start p-4 bg-blue-50 rounded-lg">
                      <AlertCircle className="h-5 w-5 text-blue-600 mr-3 mt-0.5 flex-shrink-0" />
                      <div>
                        <div className="font-semibold text-blue-900 mb-1">
                          优先级 {index + 1}
                        </div>
                        <div className="text-blue-800">{improvement}</div>
                      </div>
                    </div>
                  ))}
                </div>
                
                <div className="mt-6 p-6 bg-gradient-to-r from-blue-500 to-cyan-500 rounded-lg text-white">
                  <h3 className="text-lg font-semibold mb-3">下一步行动</h3>
                  <p className="text-blue-100 mb-4">
                    基于分析结果，我们建议您优先关注内容策略优化和品牌权威性建设。
                  </p>
                  <Button 
                    onClick={onOptimizationPlan}
                    className="bg-white text-blue-600 hover:bg-blue-50"
                  >
                    获取详细优化方案
                    <ArrowRight className="ml-2 h-4 w-4" />
                  </Button>
                </div>
              </CardContent>
            </Card>
          </TabsContent>
        </Tabs>

        {/* Call to Action */}
        <Card className="mt-12 bg-gradient-to-r from-slate-900 to-blue-900 text-white shadow-2xl">
          <CardContent className="text-center p-8">
            <FileText className="h-12 w-12 mx-auto mb-4 text-blue-300" />
            <h3 className="text-2xl font-bold mb-4">获取完整品牌分析报告</h3>
            <p className="text-blue-100 mb-6 max-w-2xl mx-auto">
              下载包含详细分析、竞争洞察和优化建议的专业PDF报告，助力您的品牌AI优化战略。
            </p>
            <Button 
              onClick={onDownloadReport}
              className="bg-gradient-to-r from-blue-500 to-cyan-500 hover:from-blue-600 hover:to-cyan-600 text-white px-8 py-3 font-semibold rounded-lg"
            >
              <Download className="mr-2 h-5 w-5" />
              立即下载PDF报告
            </Button>
          </CardContent>
        </Card>
      </div>
    </div>
  );
};

export default Results;