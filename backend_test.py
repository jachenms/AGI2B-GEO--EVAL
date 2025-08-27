#!/usr/bin/env python3
"""
Backend Test Suite for Enhanced Competitor Analysis
Tests the enhanced competitor analysis functionality with real competitor identification.
"""

import asyncio
import json
import os
import sys
import requests
import logging
import re
from datetime import datetime
from typing import Dict, Any, List

# Add backend to path for imports
sys.path.append('/app/backend')

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Get backend URL from frontend .env
BACKEND_URL = "https://smartbrand-ai-1.preview.emergentagent.com/api"

class BackendTester:
    """Comprehensive backend testing for LightRAG integration"""
    
    def __init__(self):
        self.backend_url = BACKEND_URL
        self.test_results = []
        self.analysis_id = None
        
    def log_test_result(self, test_name: str, success: bool, message: str, details: Dict = None):
        """Log test result"""
        result = {
            "test": test_name,
            "success": success,
            "message": message,
            "details": details or {},
            "timestamp": datetime.now().isoformat()
        }
        self.test_results.append(result)
        
        status = "✅ PASS" if success else "❌ FAIL"
        logger.info(f"{status} - {test_name}: {message}")
        
        if details:
            logger.info(f"Details: {json.dumps(details, indent=2, ensure_ascii=False)}")
    
    def test_backend_health(self) -> bool:
        """Test if backend is running and accessible"""
        try:
            response = requests.get(f"{self.backend_url}/", timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                self.log_test_result(
                    "Backend Health Check",
                    True,
                    "Backend is running and accessible",
                    {"status_code": response.status_code, "response": data}
                )
                return True
            else:
                self.log_test_result(
                    "Backend Health Check",
                    False,
                    f"Backend returned status {response.status_code}",
                    {"status_code": response.status_code, "response": response.text}
                )
                return False
                
        except Exception as e:
            self.log_test_result(
                "Backend Health Check",
                False,
                f"Failed to connect to backend: {str(e)}",
                {"error": str(e)}
            )
            return False
    
    def test_brand_analysis_with_knowledge_graph(self) -> bool:
        """Test brand analysis with knowledge graph integration"""
        try:
            # Test data for brand analysis
            test_data = {
                "companyName": "苹果公司",
                "location": "美国加利福尼亚州",
                "products": "iPhone, iPad, Mac, Apple Watch, AirPods",
                "industry": "消费电子",
                "additionalInfo": "全球领先的科技公司，以创新设计和高品质产品著称"
            }
            
            response = requests.post(
                f"{self.backend_url}/analyze-brand",
                json=test_data,
                timeout=60
            )
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get("success") and data.get("analysis_id"):
                    self.analysis_id = data["analysis_id"]
                    self.log_test_result(
                        "Brand Analysis with Knowledge Graph",
                        True,
                        "Brand analysis completed successfully with knowledge graph integration",
                        {
                            "analysis_id": self.analysis_id,
                            "company_name": data["data"]["companyName"],
                            "overall_score": data["data"]["overallScore"]
                        }
                    )
                    return True
                else:
                    self.log_test_result(
                        "Brand Analysis with Knowledge Graph",
                        False,
                        "Brand analysis response missing required fields",
                        {"response": data}
                    )
                    return False
            else:
                self.log_test_result(
                    "Brand Analysis with Knowledge Graph",
                    False,
                    f"Brand analysis failed with status {response.status_code}",
                    {"status_code": response.status_code, "response": response.text}
                )
                return False
                
        except Exception as e:
            self.log_test_result(
                "Brand Analysis with Knowledge Graph",
                False,
                f"Brand analysis test failed: {str(e)}",
                {"error": str(e)}
            )
            return False
    
    def test_knowledge_graph_query(self) -> bool:
        """Test knowledge graph query endpoint"""
        try:
            # Test different query modes
            test_queries = [
                {
                    "query": "苹果公司的品牌特征和竞争优势是什么？",
                    "mode": "hybrid"
                },
                {
                    "query": "分析苹果公司在消费电子行业的市场地位",
                    "mode": "global"
                },
                {
                    "query": "苹果公司的产品创新能力如何？",
                    "mode": "local"
                }
            ]
            
            all_passed = True
            
            for i, query_data in enumerate(test_queries):
                try:
                    response = requests.post(
                        f"{self.backend_url}/knowledge-graph/query",
                        json=query_data,
                        timeout=30
                    )
                    
                    if response.status_code == 200:
                        data = response.json()
                        
                        if data.get("success") and data.get("data"):
                            query_result = data["data"]
                            self.log_test_result(
                                f"Knowledge Graph Query {i+1} ({query_data['mode']})",
                                True,
                                f"Query executed successfully in {query_data['mode']} mode",
                                {
                                    "query": query_result.get("query"),
                                    "mode": query_result.get("mode"),
                                    "result_length": len(query_result.get("result", "")),
                                    "insights_count": len(query_result.get("insights", [])),
                                    "entities_count": len(query_result.get("entities", [])),
                                    "relationships_count": len(query_result.get("relationships", []))
                                }
                            )
                        else:
                            self.log_test_result(
                                f"Knowledge Graph Query {i+1} ({query_data['mode']})",
                                False,
                                "Query response missing required fields",
                                {"response": data}
                            )
                            all_passed = False
                    else:
                        self.log_test_result(
                            f"Knowledge Graph Query {i+1} ({query_data['mode']})",
                            False,
                            f"Query failed with status {response.status_code}",
                            {"status_code": response.status_code, "response": response.text}
                        )
                        all_passed = False
                        
                except Exception as e:
                    self.log_test_result(
                        f"Knowledge Graph Query {i+1} ({query_data['mode']})",
                        False,
                        f"Query test failed: {str(e)}",
                        {"error": str(e)}
                    )
                    all_passed = False
            
            return all_passed
            
        except Exception as e:
            self.log_test_result(
                "Knowledge Graph Query",
                False,
                f"Knowledge graph query test failed: {str(e)}",
                {"error": str(e)}
            )
            return False
    
    def test_knowledge_graph_insights(self) -> bool:
        """Test knowledge graph insights endpoint"""
        if not self.analysis_id:
            self.log_test_result(
                "Knowledge Graph Insights",
                False,
                "No analysis_id available for insights test",
                {}
            )
            return False
        
        try:
            response = requests.get(
                f"{self.backend_url}/knowledge-graph/insights/{self.analysis_id}",
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get("success") and data.get("data"):
                    insights_data = data["data"]
                    self.log_test_result(
                        "Knowledge Graph Insights",
                        True,
                        "Knowledge graph insights generated successfully",
                        {
                            "company_name": insights_data.get("companyName"),
                            "analysis_id": insights_data.get("analysisId"),
                            "key_entities_count": len(insights_data.get("keyEntities", [])),
                            "key_relationships_count": len(insights_data.get("keyRelationships", [])),
                            "market_insights_count": len(insights_data.get("marketInsights", [])),
                            "competitive_intelligence_count": len(insights_data.get("competitiveIntelligence", [])),
                            "strategic_recommendations_count": len(insights_data.get("strategicRecommendations", []))
                        }
                    )
                    return True
                else:
                    self.log_test_result(
                        "Knowledge Graph Insights",
                        False,
                        "Insights response missing required fields",
                        {"response": data}
                    )
                    return False
            else:
                self.log_test_result(
                    "Knowledge Graph Insights",
                    False,
                    f"Insights request failed with status {response.status_code}",
                    {"status_code": response.status_code, "response": response.text}
                )
                return False
                
        except Exception as e:
            self.log_test_result(
                "Knowledge Graph Insights",
                False,
                f"Knowledge graph insights test failed: {str(e)}",
                {"error": str(e)}
            )
            return False
    
    def test_knowledge_graph_stats(self) -> bool:
        """Test knowledge graph statistics endpoint"""
        try:
            response = requests.get(
                f"{self.backend_url}/knowledge-graph/stats",
                timeout=15
            )
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get("success") and data.get("stats"):
                    stats = data["stats"]
                    self.log_test_result(
                        "Knowledge Graph Statistics",
                        True,
                        "Knowledge graph statistics retrieved successfully",
                        {
                            "total_entities": stats.get("total_entities"),
                            "total_relationships": stats.get("total_relationships"),
                            "knowledge_coverage": stats.get("knowledge_coverage"),
                            "last_updated": stats.get("last_updated")
                        }
                    )
                    return True
                else:
                    self.log_test_result(
                        "Knowledge Graph Statistics",
                        False,
                        "Stats response missing required fields",
                        {"response": data}
                    )
                    return False
            else:
                self.log_test_result(
                    "Knowledge Graph Statistics",
                    False,
                    f"Stats request failed with status {response.status_code}",
                    {"status_code": response.status_code, "response": response.text}
                )
                return False
                
        except Exception as e:
            self.log_test_result(
                "Knowledge Graph Statistics",
                False,
                f"Knowledge graph statistics test failed: {str(e)}",
                {"error": str(e)}
            )
            return False
    
    def test_chinese_language_support(self) -> bool:
        """Test Chinese language support in knowledge graph"""
        try:
            # Test Chinese query
            chinese_query = {
                "query": "请分析中国科技公司的发展趋势和市场机会",
                "mode": "hybrid"
            }
            
            response = requests.post(
                f"{self.backend_url}/knowledge-graph/query",
                json=chinese_query,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get("success") and data.get("data"):
                    result = data["data"]["result"]
                    # Check if response contains Chinese characters
                    has_chinese = any('\u4e00' <= char <= '\u9fff' for char in result)
                    
                    self.log_test_result(
                        "Chinese Language Support",
                        True,
                        "Chinese language query processed successfully",
                        {
                            "query": chinese_query["query"],
                            "response_has_chinese": has_chinese,
                            "response_length": len(result)
                        }
                    )
                    return True
                else:
                    self.log_test_result(
                        "Chinese Language Support",
                        False,
                        "Chinese query response missing required fields",
                        {"response": data}
                    )
                    return False
            else:
                self.log_test_result(
                    "Chinese Language Support",
                    False,
                    f"Chinese query failed with status {response.status_code}",
                    {"status_code": response.status_code, "response": response.text}
                )
                return False
                
        except Exception as e:
            self.log_test_result(
                "Chinese Language Support",
                False,
                f"Chinese language support test failed: {str(e)}",
                {"error": str(e)}
            )
            return False
    
    def test_error_handling(self) -> bool:
        """Test error handling when LightRAG is not available"""
        try:
            # Test with invalid query
            invalid_query = {
                "query": "",  # Empty query
                "mode": "invalid_mode"  # Invalid mode
            }
            
            response = requests.post(
                f"{self.backend_url}/knowledge-graph/query",
                json=invalid_query,
                timeout=15
            )
            
            # Should handle gracefully, either with 400 or fallback response
            if response.status_code in [200, 400, 500]:
                data = response.json()
                
                # Check if error is handled gracefully
                if response.status_code == 200 and data.get("success"):
                    # Fallback response
                    self.log_test_result(
                        "Error Handling",
                        True,
                        "Invalid query handled with fallback response",
                        {"response": data}
                    )
                    return True
                elif response.status_code in [400, 500]:
                    # Proper error response
                    self.log_test_result(
                        "Error Handling",
                        True,
                        "Invalid query properly rejected with error response",
                        {"status_code": response.status_code, "response": data}
                    )
                    return True
                else:
                    self.log_test_result(
                        "Error Handling",
                        False,
                        "Unexpected response to invalid query",
                        {"response": data}
                    )
                    return False
            else:
                self.log_test_result(
                    "Error Handling",
                    False,
                    f"Unexpected status code for invalid query: {response.status_code}",
                    {"status_code": response.status_code, "response": response.text}
                )
                return False
                
        except Exception as e:
            self.log_test_result(
                "Error Handling",
                False,
                f"Error handling test failed: {str(e)}",
                {"error": str(e)}
            )
            return False
    
    def run_all_tests(self) -> Dict[str, Any]:
        """Run all backend tests"""
        logger.info("🚀 Starting LightRAG Knowledge Graph Backend Tests")
        logger.info(f"Backend URL: {self.backend_url}")
        
        # Test sequence
        tests = [
            ("Backend Health", self.test_backend_health),
            ("Brand Analysis with Knowledge Graph", self.test_brand_analysis_with_knowledge_graph),
            ("Knowledge Graph Query", self.test_knowledge_graph_query),
            ("Knowledge Graph Insights", self.test_knowledge_graph_insights),
            ("Knowledge Graph Statistics", self.test_knowledge_graph_stats),
            ("Chinese Language Support", self.test_chinese_language_support),
            ("Error Handling", self.test_error_handling)
        ]
        
        passed_tests = 0
        total_tests = len(tests)
        
        for test_name, test_func in tests:
            logger.info(f"\n📋 Running: {test_name}")
            try:
                if test_func():
                    passed_tests += 1
            except Exception as e:
                logger.error(f"Test {test_name} crashed: {str(e)}")
                self.log_test_result(test_name, False, f"Test crashed: {str(e)}", {"error": str(e)})
        
        # Summary
        success_rate = (passed_tests / total_tests) * 100
        
        summary = {
            "total_tests": total_tests,
            "passed_tests": passed_tests,
            "failed_tests": total_tests - passed_tests,
            "success_rate": success_rate,
            "all_tests_passed": passed_tests == total_tests,
            "test_results": self.test_results,
            "timestamp": datetime.now().isoformat()
        }
        
        logger.info(f"\n📊 TEST SUMMARY")
        logger.info(f"Total Tests: {total_tests}")
        logger.info(f"Passed: {passed_tests}")
        logger.info(f"Failed: {total_tests - passed_tests}")
        logger.info(f"Success Rate: {success_rate:.1f}%")
        
        if passed_tests == total_tests:
            logger.info("🎉 ALL TESTS PASSED!")
        else:
            logger.warning("⚠️  SOME TESTS FAILED")
            
            # Log failed tests
            failed_tests = [result for result in self.test_results if not result["success"]]
            for failed_test in failed_tests:
                logger.error(f"❌ {failed_test['test']}: {failed_test['message']}")
        
        return summary


def main():
    """Main test execution"""
    tester = BackendTester()
    
    try:
        summary = tester.run_all_tests()
        
        # Save results to file
        with open('/app/backend_test_results.json', 'w', encoding='utf-8') as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)
        
        logger.info(f"\n📄 Test results saved to: /app/backend_test_results.json")
        
        # Exit with appropriate code
        if summary["all_tests_passed"]:
            sys.exit(0)
        else:
            sys.exit(1)
            
    except Exception as e:
        logger.error(f"Test execution failed: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()