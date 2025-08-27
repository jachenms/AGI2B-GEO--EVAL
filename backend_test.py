#!/usr/bin/env python3
"""
Backend Test Suite for Perplexity API Model Updates and Real Data Search
Tests the fixed Perplexity API integration with updated model and real data search functionality.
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

class PerplexityAPITester:
    """Test Perplexity API model updates and real data search functionality"""
    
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
    
    def test_perplexity_api_no_400_errors(self) -> bool:
        """Test that Perplexity API calls don't return 400 errors"""
        try:
            # Test data for NVIDIA as specified in the request
            test_data = {
                "companyName": "英伟达",
                "location": "北京", 
                "products": "GPU芯片, 人工智能处理器",
                "industry": "科技互联网"
            }
            
            logger.info("🔍 Testing Perplexity API integration for 400 error fixes...")
            
            start_time = datetime.now()
            response = requests.post(
                f"{self.backend_url}/analyze-brand",
                json=test_data,
                timeout=180  # Extended timeout for API calls
            )
            end_time = datetime.now()
            response_time = (end_time - start_time).total_seconds()
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get("success") and data.get("analysis_id"):
                    self.analysis_id = data["analysis_id"]
                    
                    # Check if the response indicates successful API calls
                    analysis_data = data["data"]
                    
                    # Validate that we got meaningful data (not error responses)
                    has_meaningful_data = (
                        analysis_data.get("competitors") and 
                        len(analysis_data.get("competitors", [])) > 0 and
                        analysis_data.get("overallScore", 0) > 0
                    )
                    
                    self.log_test_result(
                        "Perplexity API 400 Error Fix",
                        has_meaningful_data,
                        f"API calls completed in {response_time:.1f}s with {'meaningful' if has_meaningful_data else 'limited'} data",
                        {
                            "analysis_id": self.analysis_id,
                            "response_time_seconds": response_time,
                            "overall_score": analysis_data.get("overallScore"),
                            "competitors_count": len(analysis_data.get("competitors", [])),
                            "has_meaningful_data": has_meaningful_data
                        }
                    )
                    return has_meaningful_data
                else:
                    self.log_test_result(
                        "Perplexity API 400 Error Fix",
                        False,
                        "Analysis response missing required fields",
                        {"response": data}
                    )
                    return False
            else:
                self.log_test_result(
                    "Perplexity API 400 Error Fix",
                    False,
                    f"API request failed with status {response.status_code}",
                    {"status_code": response.status_code, "response": response.text}
                )
                return False
                
        except Exception as e:
            self.log_test_result(
                "Perplexity API 400 Error Fix",
                False,
                f"Perplexity API test failed: {str(e)}",
                {"error": str(e)}
            )
            return False
    
    def test_real_nvidia_competitor_data(self) -> bool:
        """Test that NVIDIA competitor analysis returns real competitors (AMD, Intel, etc.)"""
        if not self.analysis_id:
            self.log_test_result(
                "Real NVIDIA Competitor Data",
                False,
                "No analysis_id available for competitor data test",
                {}
            )
            return False
        
        try:
            # Get the analysis results to examine competitor data
            response = requests.get(
                f"{self.backend_url}/analysis/{self.analysis_id}",
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get("success"):
                    competitors = data["data"].get("competitors", [])
                    
                    # Expected real competitors for NVIDIA
                    expected_real_competitors = [
                        "AMD", "Intel", "高通", "Qualcomm", "博通", "Broadcom", 
                        "英特尔", "超威半导体", "联发科", "MediaTek", "ARM", "苹果", "Apple"
                    ]
                    
                    # Generic names that should NOT appear
                    generic_names = [
                        "华为技术", "腾讯", "阿里巴巴", "百度", "小米科技"
                    ]
                    
                    # Analyze competitor data
                    real_competitors_found = []
                    generic_competitors_found = []
                    
                    for competitor in competitors:
                        competitor_name = competitor.get("name", "")
                        
                        # Check for real GPU/AI competitors
                        for expected in expected_real_competitors:
                            if expected.lower() in competitor_name.lower() or competitor_name.lower() in expected.lower():
                                real_competitors_found.append(competitor_name)
                                break
                        
                        # Check for generic tech companies (should not appear for NVIDIA)
                        for generic in generic_names:
                            if generic in competitor_name:
                                generic_competitors_found.append(competitor_name)
                    
                    # Success criteria: at least 1 real competitor and no generic tech companies
                    has_real_competitors = len(real_competitors_found) > 0
                    no_generic_companies = len(generic_competitors_found) == 0
                    success = has_real_competitors and no_generic_companies
                    
                    message = ""
                    if success:
                        message = f"✅ Found real GPU competitors: {', '.join(real_competitors_found)}"
                    else:
                        issues = []
                        if not has_real_competitors:
                            issues.append("No real GPU competitors found")
                        if not no_generic_companies:
                            issues.append(f"Generic tech companies found: {', '.join(generic_competitors_found)}")
                        message = f"❌ Issues: {'; '.join(issues)}"
                    
                    self.log_test_result(
                        "Real NVIDIA Competitor Data",
                        success,
                        message,
                        {
                            "total_competitors": len(competitors),
                            "real_competitors_found": real_competitors_found,
                            "generic_competitors_found": generic_competitors_found,
                            "all_competitors": [c.get("name") for c in competitors],
                            "has_real_competitors": has_real_competitors,
                            "no_generic_companies": no_generic_companies
                        }
                    )
                    
                    return success
                else:
                    self.log_test_result(
                        "Real NVIDIA Competitor Data",
                        False,
                        "Failed to retrieve analysis data",
                        {"response": data}
                    )
                    return False
            else:
                self.log_test_result(
                    "Real NVIDIA Competitor Data",
                    False,
                    f"Failed to get analysis with status {response.status_code}",
                    {"status_code": response.status_code}
                )
                return False
                
        except Exception as e:
            self.log_test_result(
                "Real NVIDIA Competitor Data",
                False,
                f"Real competitor data test failed: {str(e)}",
                {"error": str(e)}
            )
            return False
    
    def test_company_research_real_data(self) -> bool:
        """Test that company research methods return real data, not placeholders"""
        if not self.analysis_id:
            self.log_test_result(
                "Company Research Real Data",
                False,
                "No analysis_id available for research data test",
                {}
            )
            return False
        
        try:
            # Get the analysis results to examine research data quality
            response = requests.get(
                f"{self.backend_url}/analysis/{self.analysis_id}",
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get("success"):
                    analysis_data = data["data"]
                    
                    # Check for placeholder/generic data indicators
                    placeholder_indicators = [
                        "暂未找到", "未找到相关", "placeholder", "示例", "测试数据",
                        "generic", "default", "暂无", "待补充"
                    ]
                    
                    # Analyze different data fields for real content
                    data_quality_checks = {
                        "company_name": analysis_data.get("companyName", ""),
                        "overall_score": analysis_data.get("overallScore", 0),
                        "brand_archetype": analysis_data.get("brandArchetype", ""),
                        "competitive_position": analysis_data.get("competitivePosition", ""),
                        "narrative_themes": analysis_data.get("narrativeThemes", []),
                        "strengths": analysis_data.get("strengths", []),
                        "improvements": analysis_data.get("improvements", [])
                    }
                    
                    # Check for placeholder content
                    has_placeholders = False
                    placeholder_fields = []
                    
                    for field, value in data_quality_checks.items():
                        value_str = str(value).lower()
                        for indicator in placeholder_indicators:
                            if indicator in value_str:
                                has_placeholders = True
                                placeholder_fields.append(field)
                                break
                    
                    # Check for meaningful scores and data
                    has_meaningful_score = analysis_data.get("overallScore", 0) > 30
                    has_narrative_themes = len(analysis_data.get("narrativeThemes", [])) > 0
                    has_strengths = len(analysis_data.get("strengths", [])) > 0
                    
                    # Success criteria
                    success = (
                        not has_placeholders and
                        has_meaningful_score and
                        has_narrative_themes and
                        has_strengths
                    )
                    
                    message = ""
                    if success:
                        message = f"✅ Real data found with score {analysis_data.get('overallScore')} and {len(analysis_data.get('narrativeThemes', []))} themes"
                    else:
                        issues = []
                        if has_placeholders:
                            issues.append(f"Placeholder data in: {', '.join(placeholder_fields)}")
                        if not has_meaningful_score:
                            issues.append("Low/invalid score")
                        if not has_narrative_themes:
                            issues.append("No narrative themes")
                        if not has_strengths:
                            issues.append("No strengths identified")
                        message = f"❌ Data quality issues: {'; '.join(issues)}"
                    
                    self.log_test_result(
                        "Company Research Real Data",
                        success,
                        message,
                        {
                            "has_placeholders": has_placeholders,
                            "placeholder_fields": placeholder_fields,
                            "overall_score": analysis_data.get("overallScore"),
                            "narrative_themes_count": len(analysis_data.get("narrativeThemes", [])),
                            "strengths_count": len(analysis_data.get("strengths", [])),
                            "data_quality_summary": data_quality_checks
                        }
                    )
                    
                    return success
                else:
                    self.log_test_result(
                        "Company Research Real Data",
                        False,
                        "Failed to retrieve analysis data",
                        {"response": data}
                    )
                    return False
            else:
                self.log_test_result(
                    "Company Research Real Data",
                    False,
                    f"Failed to get analysis with status {response.status_code}",
                    {"status_code": response.status_code}
                )
                return False
                
        except Exception as e:
            self.log_test_result(
                "Company Research Real Data",
                False,
                f"Company research data test failed: {str(e)}",
                {"error": str(e)}
            )
            return False
    
    def test_website_access_functionality(self) -> bool:
        """Test _find_official_website and _deep_scrape_website functionality"""
        try:
            # Test with a different company to verify website access
            test_data = {
                "companyName": "苹果",
                "location": "全球",
                "products": "iPhone, iPad, Mac",
                "industry": "科技互联网"
            }
            
            logger.info("🌐 Testing website access and scraping functionality...")
            
            start_time = datetime.now()
            response = requests.post(
                f"{self.backend_url}/analyze-brand",
                json=test_data,
                timeout=180
            )
            end_time = datetime.now()
            response_time = (end_time - start_time).total_seconds()
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get("success"):
                    analysis_data = data["data"]
                    
                    # Check for indicators of successful website access
                    has_detailed_analysis = (
                        analysis_data.get("overallScore", 0) > 50 and
                        len(analysis_data.get("strengths", [])) >= 2 and
                        len(analysis_data.get("narrativeThemes", [])) >= 2
                    )
                    
                    # Check response time (website scraping should take some time)
                    reasonable_response_time = 15 <= response_time <= 120
                    
                    success = has_detailed_analysis and reasonable_response_time
                    
                    self.log_test_result(
                        "Website Access Functionality",
                        success,
                        f"Website access test {'successful' if success else 'needs improvement'} - {response_time:.1f}s response time",
                        {
                            "response_time_seconds": response_time,
                            "overall_score": analysis_data.get("overallScore"),
                            "strengths_count": len(analysis_data.get("strengths", [])),
                            "themes_count": len(analysis_data.get("narrativeThemes", [])),
                            "has_detailed_analysis": has_detailed_analysis,
                            "reasonable_response_time": reasonable_response_time
                        }
                    )
                    
                    return success
                else:
                    self.log_test_result(
                        "Website Access Functionality",
                        False,
                        "Analysis request failed",
                        {"response": data}
                    )
                    return False
            else:
                self.log_test_result(
                    "Website Access Functionality",
                    False,
                    f"API request failed with status {response.status_code}",
                    {"status_code": response.status_code}
                )
                return False
                
        except Exception as e:
            self.log_test_result(
                "Website Access Functionality",
                False,
                f"Website access test failed: {str(e)}",
                {"error": str(e)}
            )
            return False
    
    def test_model_update_effectiveness(self) -> bool:
        """Test that the updated Perplexity model (llama-3.1-sonar-large-32k-online) is working"""
        try:
            # Test with multiple companies to verify model effectiveness
            test_companies = [
                {
                    "companyName": "微软",
                    "location": "全球",
                    "products": "Windows, Office, Azure",
                    "industry": "科技互联网"
                },
                {
                    "companyName": "阿里巴巴",
                    "location": "中国",
                    "products": "电商平台, 云计算",
                    "industry": "科技互联网"
                }
            ]
            
            successful_analyses = 0
            total_tests = len(test_companies)
            
            for i, test_company in enumerate(test_companies):
                logger.info(f"🤖 Testing model effectiveness for {test_company['companyName']}...")
                
                try:
                    response = requests.post(
                        f"{self.backend_url}/analyze-brand",
                        json=test_company,
                        timeout=120
                    )
                    
                    if response.status_code == 200:
                        data = response.json()
                        if data.get("success"):
                            analysis_data = data["data"]
                            
                            # Check for quality indicators
                            quality_score = 0
                            
                            # Score based on completeness
                            if analysis_data.get("overallScore", 0) > 40:
                                quality_score += 25
                            if len(analysis_data.get("competitors", [])) >= 3:
                                quality_score += 25
                            if len(analysis_data.get("strengths", [])) >= 2:
                                quality_score += 25
                            if len(analysis_data.get("narrativeThemes", [])) >= 2:
                                quality_score += 25
                            
                            # Consider it successful if quality score >= 75
                            if quality_score >= 75:
                                successful_analyses += 1
                                
                except Exception as e:
                    logger.warning(f"Model test failed for {test_company['companyName']}: {str(e)}")
                    continue
            
            success_rate = (successful_analyses / total_tests) * 100
            success = success_rate >= 50  # At least 50% success rate
            
            self.log_test_result(
                "Model Update Effectiveness",
                success,
                f"Model effectiveness test: {successful_analyses}/{total_tests} successful ({success_rate:.1f}%)",
                {
                    "successful_analyses": successful_analyses,
                    "total_tests": total_tests,
                    "success_rate_percent": success_rate,
                    "model_working": success
                }
            )
            
            return success
            
        except Exception as e:
            self.log_test_result(
                "Model Update Effectiveness",
                False,
                f"Model effectiveness test failed: {str(e)}",
                {"error": str(e)}
            )
            return False
    
    def run_all_tests(self) -> Dict[str, Any]:
        """Run all Perplexity API model update and real data search tests"""
        logger.info("🚀 Starting Perplexity API Model Update and Real Data Search Tests")
        logger.info(f"Backend URL: {self.backend_url}")
        
        # Test sequence
        tests = [
            ("Backend Health Check", self.test_backend_health),
            ("Perplexity API 400 Error Fix", self.test_perplexity_api_no_400_errors),
            ("Real NVIDIA Competitor Data", self.test_real_nvidia_competitor_data),
            ("Company Research Real Data", self.test_company_research_real_data),
            ("Website Access Functionality", self.test_website_access_functionality),
            ("Model Update Effectiveness", self.test_model_update_effectiveness)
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
        
        logger.info(f"\n📊 PERPLEXITY API MODEL UPDATE TEST SUMMARY")
        logger.info(f"Total Tests: {total_tests}")
        logger.info(f"Passed: {passed_tests}")
        logger.info(f"Failed: {total_tests - passed_tests}")
        logger.info(f"Success Rate: {success_rate:.1f}%")
        
        if passed_tests == total_tests:
            logger.info("🎉 ALL PERPLEXITY API TESTS PASSED!")
        else:
            logger.warning("⚠️  SOME TESTS FAILED")
            
            # Log failed tests
            failed_tests = [result for result in self.test_results if not result["success"]]
            for failed_test in failed_tests:
                logger.error(f"❌ {failed_test['test']}: {failed_test['message']}")
        
        return summary


def main():
    """Main test execution"""
    tester = PerplexityAPITester()
    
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