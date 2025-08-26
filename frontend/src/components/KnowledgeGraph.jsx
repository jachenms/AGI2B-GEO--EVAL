import React, { useState, useEffect } from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from './ui/card';
import { Button } from './ui/button';
import { Input } from './ui/input';
import { Badge } from './ui/badge';
import { Textarea } from './ui/textarea';
import { Loader2, Search, Network, Brain, TrendingUp, Users, Target } from 'lucide-react';

const KnowledgeGraph = ({ analysisId, companyName }) => {
  const [insights, setInsights] = useState(null);
  const [queryResult, setQueryResult] = useState(null);
  const [query, setQuery] = useState('');
  const [queryMode, setQueryMode] = useState('hybrid');
  const [loading, setLoading] = useState(false);
  const [insightsLoading, setInsightsLoading] = useState(false);

  const backendUrl = import.meta.env.REACT_APP_BACKEND_URL || process.env.REACT_APP_BACKEND_URL;

  // Load insights when component mounts
  useEffect(() => {
    if (analysisId) {
      loadKnowledgeGraphInsights();
    }
  }, [analysisId]);

  const loadKnowledgeGraphInsights = async () => {
    setInsightsLoading(true);
    try {
      const response = await fetch(`${backendUrl}/api/knowledge-graph/insights/${analysisId}`);
      const data = await response.json();
      
      if (data.success) {
        setInsights(data.data);
      } else {
        console.error('获取知识图谱洞察失败:', data.message);
      }
    } catch (error) {
      console.error('知识图谱洞察请求失败:', error);
    } finally {
      setInsightsLoading(false);
    }
  };

  const executeQuery = async () => {
    if (!query.trim()) return;
    
    setLoading(true);
    try {
      const response = await fetch(`${backendUrl}/api/knowledge-graph/query`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          query: query.trim(),
          mode: queryMode,
          analysis_id: analysisId
        }),
      });

      const data = await response.json();
      
      if (data.success) {
        setQueryResult(data.data);
      } else {
        console.error('知识图谱查询失败:', data.message);
      }
    } catch (error) {
      console.error('知识图谱查询请求失败:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      executeQuery();
    }
  };

  const queryModes = [
    { value: 'naive', label: '简单模式', description: '基础查询' },
    { value: 'local', label: '局部模式', description: '局部关联查询' },
    { value: 'global', label: '全局模式', description: '全局视角查询' },
    { value: 'hybrid', label: '混合模式', description: '综合智能查询' }
  ];

  return (
    <div className="space-y-6">
      {/* Knowledge Graph Header */}
      <div className="text-center">
        <div className="flex items-center justify-center gap-2 mb-4">
          <Network className="w-8 h-8 text-blue-600" />
          <h2 className="text-2xl font-bold text-gray-900">知识图谱洞察</h2>
        </div>
        <p className="text-gray-600">基于LightRAG的企业知识智能搜索与分析</p>
      </div>

      {/* Knowledge Graph Insights */}
      {insightsLoading ? (
        <Card>
          <CardContent className="p-8 text-center">
            <Loader2 className="w-8 h-8 animate-spin mx-auto mb-4 text-blue-600" />
            <p className="text-gray-600">正在生成知识图谱洞察...</p>
          </CardContent>
        </Card>
      ) : insights ? (
        <div className="grid gap-6">
          {/* Knowledge Summary */}
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Brain className="w-5 h-5 text-blue-600" />
                知识图谱总结
              </CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-gray-700 leading-relaxed">{insights.knowledgeSummary}</p>
            </CardContent>
          </Card>

          {/* Key Insights Grid */}
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4">
            {/* Key Entities */}
            <Card>
              <CardHeader>
                <CardTitle className="text-lg flex items-center gap-2">
                  <Target className="w-4 h-4 text-green-600" />
                  核心实体
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="flex flex-wrap gap-2">
                  {(insights.keyEntities || []).map((entity, index) => (
                    <Badge key={index} variant="secondary" className="bg-green-50 text-green-700">
                      {entity}
                    </Badge>
                  ))}
                </div>
              </CardContent>
            </Card>

            {/* Key Relationships */}
            <Card>
              <CardHeader>
                <CardTitle className="text-lg flex items-center gap-2">
                  <Network className="w-4 h-4 text-blue-600" />
                  关键关系
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-2">
                  {(insights.keyRelationships || []).map((relationship, index) => (
                    <div key={index} className="text-sm text-gray-600 bg-blue-50 p-2 rounded">
                      {relationship}
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>

            {/* Market Insights */}
            <Card>
              <CardHeader>
                <CardTitle className="text-lg flex items-center gap-2">
                  <TrendingUp className="w-4 h-4 text-purple-600" />
                  市场洞察
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-2">
                  {(insights.marketInsights || []).map((insight, index) => (
                    <div key={index} className="text-sm text-gray-600 bg-purple-50 p-2 rounded">
                      {insight}
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>
          </div>

          {/* Competitive Intelligence and Strategic Recommendations */}
          <div className="grid md:grid-cols-2 gap-4">
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Users className="w-5 h-5 text-orange-600" />
                  竞争情报
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-3">
                  {(insights.competitiveIntelligence || []).map((intelligence, index) => (
                    <div key={index} className="text-sm text-gray-700 border-l-4 border-orange-200 pl-3">
                      {intelligence}
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>

            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Target className="w-5 h-5 text-red-600" />
                  战略建议
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-3">
                  {(insights.strategicRecommendations || []).map((recommendation, index) => (
                    <div key={index} className="text-sm text-gray-700 border-l-4 border-red-200 pl-3">
                      {recommendation}
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>
          </div>
        </div>
      ) : (
        <Card>
          <CardContent className="p-8 text-center">
            <Network className="w-12 h-12 mx-auto mb-4 text-gray-400" />
            <h3 className="text-lg font-semibold text-gray-700 mb-2">知识图谱正在构建</h3>
            <p className="text-gray-600">请稍后查看更详细的洞察分析</p>
            <Button 
              onClick={loadKnowledgeGraphInsights} 
              className="mt-4"
              variant="outline"
            >
              重新加载
            </Button>
          </CardContent>
        </Card>
      )}

      {/* Interactive Query Section */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Search className="w-5 h-5 text-blue-600" />
            智能知识查询
          </CardTitle>
          <CardDescription>
            与知识图谱交互，获取个性化洞察
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          {/* Query Mode Selection */}
          <div>
            <label className="text-sm font-medium text-gray-700 mb-2 block">查询模式</label>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-2">
              {queryModes.map((mode) => (
                <Button
                  key={mode.value}
                  variant={queryMode === mode.value ? "default" : "outline"}
                  size="sm"
                  onClick={() => setQueryMode(mode.value)}
                  className="text-xs"
                >
                  {mode.label}
                </Button>
              ))}
            </div>
            <p className="text-xs text-gray-500 mt-1">
              {queryModes.find(m => m.value === queryMode)?.description}
            </p>
          </div>

          {/* Query Input */}
          <div>
            <label className="text-sm font-medium text-gray-700 mb-2 block">
              查询问题 (关于 {companyName})
            </label>
            <div className="flex gap-2">
              <Input
                placeholder={`例如: ${companyName}的主要竞争优势是什么？`}
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                onKeyPress={handleKeyPress}
                className="flex-1"
              />
              <Button 
                onClick={executeQuery} 
                disabled={loading || !query.trim()}
                className="min-w-[80px]"
              >
                {loading ? <Loader2 className="w-4 h-4 animate-spin" /> : <Search className="w-4 h-4" />}
              </Button>
            </div>
          </div>

          {/* Query Result */}
          {queryResult && (
            <div className="mt-6">
              <h4 className="font-semibold text-gray-800 mb-3">查询结果</h4>
              <Card className="bg-gray-50">
                <CardContent className="p-4">
                  <div className="mb-4">
                    <div className="flex items-center gap-2 mb-2">
                      <Badge variant="outline" className="text-xs">
                        {queryModes.find(m => m.value === queryResult.mode)?.label}
                      </Badge>
                      <span className="text-xs text-gray-500">
                        {new Date(queryResult.createdAt).toLocaleString('zh-CN')}
                      </span>
                    </div>
                    <p className="text-sm font-medium text-gray-700 mb-2">
                      查询: {queryResult.query}
                    </p>
                  </div>
                  
                  <div className="prose prose-sm max-w-none">
                    <div className="bg-white p-4 rounded border">
                      <p className="text-gray-700 leading-relaxed whitespace-pre-wrap">
                        {queryResult.result}
                      </p>
                    </div>
                  </div>

                  {/* Query Insights */}
                  {queryResult.insights && queryResult.insights.length > 0 && (
                    <div className="mt-4">
                      <h5 className="text-sm font-semibold text-gray-700 mb-2">关键洞察</h5>
                      <div className="flex flex-wrap gap-2">
                        {queryResult.insights.map((insight, index) => (
                          <Badge key={index} variant="secondary" className="text-xs">
                            {insight}
                          </Badge>
                        ))}
                      </div>
                    </div>
                  )}
                </CardContent>
              </Card>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
};

export default KnowledgeGraph;