import React, { useState } from "react";
import "./App.css";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import { Toaster } from "./components/ui/toaster";
import { useToast } from "./hooks/use-toast";

// Import Components
import Hero from "./components/Hero";
import Features from "./components/Features";
import HowItWorks from "./components/HowItWorks";
import Results from "./components/Results";
import FAQ from "./components/FAQ";
import Footer from "./components/Footer";

function App() {
  const [currentView, setCurrentView] = useState("home");
  const [analysisData, setAnalysisData] = useState(null);
  const { toast } = useToast();

  const handleAnalyze = (formData) => {
    // Simulate analysis process
    toast({
      title: "分析开始",
      description: `正在分析 ${formData.companyName} 的AI引擎表现...`,
    });

    // Simulate loading time
    setTimeout(() => {
      setAnalysisData(formData);
      setCurrentView("results");
      toast({
        title: "分析完成",
        description: "品牌分析报告已生成！",
      });
    }, 3000);
  };

  const handleNewAnalysis = () => {
    setCurrentView("home");
    setAnalysisData(null);
  };

  const handleDownloadReport = () => {
    toast({
      title: "报告下载",
      description: "正在准备您的PDF报告...",
    });
    
    // Simulate PDF generation
    setTimeout(() => {
      toast({
        title: "下载成功",
        description: "品牌分析报告已下载到您的设备！",
      });
    }, 2000);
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
                  <Hero onAnalyze={handleAnalyze} />
                  <Features />
                  <HowItWorks onStartAnalysis={scrollToForm} />
                  <FAQ />
                  <Footer />
                </>
              ) : (
                <Results 
                  brandName={analysisData?.companyName || "示例品牌"}
                  onNewAnalysis={handleNewAnalysis}
                  onDownloadReport={handleDownloadReport}
                />
              )}
              <Toaster />
            </div>
          } />
        </Routes>
      </BrowserRouter>
    </div>
  );
}

export default App;
