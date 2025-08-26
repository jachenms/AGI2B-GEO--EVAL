import React, { useState } from "react";
import "./App.css";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import { Toaster } from "./components/ui/toaster";
import { useToast } from "./hooks/use-toast";
import axios from "axios";

// Import Components
import Hero from "./components/Hero";
import Features from "./components/Features";
import HowItWorks from "./components/HowItWorks";
import Results from "./components/Results";
import OptimizationPlan from "./components/OptimizationPlan";
import FAQ from "./components/FAQ";
import Footer from "./components/Footer";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

function App() {
  const [currentView, setCurrentView] = useState("home");
  const [analysisData, setAnalysisData] = useState(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const { toast } = useToast();

  const handleAnalyze = async (formData) => {
    setIsAnalyzing(true);
    
    toast({
      title: "分析开始",
      description: `正在分析 ${formData.companyName} 的AI引擎表现，这可能需要30-60秒...`,
    });

    try {
      // 调用后端API进行真实的AI分析
      console.log("Making API request to:", `${API}/analyze-brand`);
      const response = await axios.post(`${API}/analyze-brand`, {
        companyName: formData.companyName,
        location: formData.location,
        products: formData.products,
        industry: formData.industry
      }, {
        timeout: 180000, // 3 minutes timeout - analysis takes ~2 minutes
        headers: {
          'Content-Type': 'application/json',
        }
      });
      
      console.log("API response received:", response.data);

      if (response.data.success) {
        console.log("Analysis successful, data:", response.data.data);
        setAnalysisData(response.data.data);
        setCurrentView("results");
        
        toast({
          title: "分析完成",
          description: `${formData.companyName} 的品牌分析报告已生成！综合评分：${response.data.data.overallScore}/100`,
        });
      } else {
        console.error("Analysis failed, response:", response.data);
        throw new Error(response.data.message || "分析失败");
      }
      
    } catch (error) {
      console.error("分析错误:", error);
      console.error("Error details:", {
        message: error.message,
        response: error.response?.data,
        status: error.response?.status,
        code: error.code,
        config: error.config
      });
      
      let errorMessage = "分析过程中发生错误，请稍后重试";
      
      if (error.code === 'ECONNABORTED') {
        errorMessage = "请求超时，分析时间较长，请稍后重试";
      } else if (error.code === 'ERR_NETWORK') {
        errorMessage = "网络连接错误，请检查网络设置";
      } else if (error.response?.status === 500) {
        errorMessage = "服务器内部错误，请稍后重试";
      } else if (error.response?.data?.detail) {
        errorMessage = error.response.data.detail;
      } else if (error.message) {
        errorMessage = error.message;
      }
      
      console.log("Final error message:", errorMessage);
      console.log("Calling toast with error...");
      
      toast({
        title: "分析失败",
        description: errorMessage,
        variant: "destructive"
      });
      
      console.log("Toast called successfully");
    } finally {
      setIsAnalyzing(false);
    }
  };

  const handleNewAnalysis = () => {
    setCurrentView("home");
    setAnalysisData(null);
  };

  const handleOptimizationPlan = () => {
    setCurrentView("optimization");
  };

  const handleBackToResults = () => {
    setCurrentView("results");
  };

  const handleDownloadReport = async () => {
    if (!analysisData?.id) {
      toast({
        title: "错误",
        description: "无法找到分析报告ID",
        variant: "destructive"
      });
      return;
    }

    toast({
      title: "报告生成中",
      description: "正在生成您的PDF报告，请稍候...",
    });
    
    try {
      const response = await axios.get(`${API}/generate-report/${analysisData.id}`, {
        responseType: 'blob'
      });
      
      // 创建下载链接
      const blob = new Blob([response.data], { type: 'application/pdf' });
      const downloadUrl = window.URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = downloadUrl;
      link.download = `${analysisData.companyName}_品牌分析报告_${new Date().toISOString().split('T')[0]}.pdf`;
      
      // 触发下载
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      window.URL.revokeObjectURL(downloadUrl);
      
      toast({
        title: "下载成功",
        description: "品牌分析报告PDF已下载到您的设备！",
      });
      
    } catch (error) {
      console.error("下载错误:", error);
      
      toast({
        title: "下载失败",
        description: "PDF报告生成失败，请稍后重试",
        variant: "destructive"
      });
    }
  };

  const scrollToForm = () => {
    if (currentView === "home") {
      document.querySelector('form')?.scrollIntoView({ behavior: 'smooth' });
    } else {
      setCurrentView("home");
      setTimeout(() => {
        document.querySelector('form')?.scrollIntoView({ behavior: 'smooth' });
      }, 100);
    }
  };

  return (
    <div className="App">
      <BrowserRouter>
        <Routes>
          <Route path="/" element={
            <div className="min-h-screen">
              {currentView === "home" ? (
                <>
                  <Hero onAnalyze={handleAnalyze} isAnalyzing={isAnalyzing} />
                  <Features />
                  <HowItWorks onStartAnalysis={scrollToForm} />
                  <FAQ />
                  <Footer />
                </>
              ) : currentView === "results" ? (
                <Results 
                  analysisData={analysisData}
                  onNewAnalysis={handleNewAnalysis}
                  onDownloadReport={handleDownloadReport}
                  onOptimizationPlan={handleOptimizationPlan}
                />
              ) : currentView === "optimization" ? (
                <OptimizationPlan 
                  analysisId={analysisData?.id}
                  onBack={handleBackToResults}
                />
              ) : null}
              <Toaster />
            </div>
          } />
        </Routes>
      </BrowserRouter>
    </div>
  );
}

export default App;
