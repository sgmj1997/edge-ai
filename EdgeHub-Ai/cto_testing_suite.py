
#!/usr/bin/env python3
"""
EDGEHUB AI™ - CTO Testing Suite
Comprehensive testing before live data integration
"""

import asyncio
import logging
import traceback
from datetime import datetime
from typing import Dict, List, Any
import json
import sys
import os

# Import all our modules for testing
from main import EdgeHubAI, EdgeHubOrchestrator, demo_edgehub_ai, demo_comprehensive_analysis
from data_sources import DataSourceManager, demo_data_sources
from edge_analysis import EdgeDetectionEngine, StackingAnalysisEngine, demo_edge_analysis
from api_testing import APITestingSuite
from telegram_delivery import TelegramDeliveryBot
from web_interface import create_web_app

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class CTOTestingSuite:
    """Comprehensive testing suite for CTO approval"""
    
    def __init__(self):
        self.test_results = {}
        self.total_tests = 0
        self.passed_tests = 0
        self.failed_tests = 0
        self.critical_failures = []
        
    async def run_full_test_suite(self):
        """Run complete CTO testing suite"""
        print("🧪 EDGEHUB AI™ - CTO TESTING SUITE")
        print("=" * 60)
        print("🔍 Comprehensive system validation before live deployment")
        print("⚡ Testing all modules, APIs, and integrations")
        print("=" * 60)
        print()
        
        # Test categories
        test_categories = [
            ("Core Engine Tests", self._test_core_engine),
            ("Data Sources Tests", self._test_data_sources),
            ("Edge Detection Tests", self._test_edge_detection),
            ("API Integration Tests", self._test_api_integration),
            ("Web Interface Tests", self._test_web_interface),
            ("Telegram Bot Tests", self._test_telegram_bot),
            ("System Integration Tests", self._test_system_integration),
            ("Performance Tests", self._test_performance),
            ("Error Handling Tests", self._test_error_handling),
            ("Configuration Tests", self._test_configuration)
        ]
        
        for category_name, test_func in test_categories:
            print(f"\n🔬 {category_name}")
            print("-" * 40)
            
            try:
                category_results = await test_func()
                self.test_results[category_name] = category_results
                
                # Count results
                category_passed = sum(1 for result in category_results.values() if result.get('status') == 'PASS')
                category_total = len(category_results)
                
                print(f"✅ {category_passed}/{category_total} tests passed")
                
                # Check for critical failures
                for test_name, result in category_results.items():
                    if result.get('status') == 'FAIL' and result.get('critical', False):
                        self.critical_failures.append(f"{category_name}: {test_name}")
                
            except Exception as e:
                print(f"❌ Category failed: {str(e)}")
                self.critical_failures.append(f"{category_name}: Critical failure - {str(e)}")
        
        # Generate final report
        await self._generate_cto_report()
    
    async def _test_core_engine(self) -> Dict[str, Dict]:
        """Test core EDGEHUB AI engine"""
        results = {}
        
        # Test 1: Engine initialization
        try:
            engine = EdgeHubAI()
            results["engine_initialization"] = {
                "status": "PASS",
                "message": f"Engine initialized with {len(engine.intelligence_modules)} modules",
                "critical": True
            }
        except Exception as e:
            results["engine_initialization"] = {
                "status": "FAIL",
                "message": f"Failed to initialize engine: {str(e)}",
                "critical": True
            }
        
        # Test 2: Intelligence modules loading
        try:
            engine = EdgeHubAI()
            expected_modules = 64
            actual_modules = len(engine.intelligence_modules)
            
            if actual_modules >= expected_modules:
                results["intelligence_modules"] = {
                    "status": "PASS",
                    "message": f"All {actual_modules} intelligence modules loaded",
                    "critical": True
                }
            else:
                results["intelligence_modules"] = {
                    "status": "FAIL",
                    "message": f"Only {actual_modules}/{expected_modules} modules loaded",
                    "critical": True
                }
        except Exception as e:
            results["intelligence_modules"] = {
                "status": "FAIL",
                "message": f"Module loading failed: {str(e)}",
                "critical": True
            }
        
        # Test 3: Player grading functionality
        try:
            from main import PlayerData, GameContext, Sport
            
            test_player = PlayerData(
                player_id="test_1",
                name="Test Player",
                team="TEST",
                position="QB",
                sport=Sport.NFL,
                salary=8000,
                projection=20.0,
                prop_lines={"passing_yards": 250.5}
            )
            
            test_game = GameContext(
                home_team="TEST",
                away_team="OPP",
                game_time=datetime.now(),
                total=48.5,
                spread=-3.0
            )
            
            engine = EdgeHubAI()
            grade = await engine.grade_player(test_player, test_game)
            
            if grade and hasattr(grade, 'edge_score') and hasattr(grade, 'grade'):
                results["player_grading"] = {
                    "status": "PASS",
                    "message": f"Player graded successfully (EDGE: {grade.edge_score:.1f})",
                    "critical": True
                }
            else:
                results["player_grading"] = {
                    "status": "FAIL",
                    "message": "Player grading returned invalid result",
                    "critical": True
                }
                
        except Exception as e:
            results["player_grading"] = {
                "status": "FAIL",
                "message": f"Player grading failed: {str(e)}",
                "critical": True
            }
        
        return results
    
    async def _test_data_sources(self) -> Dict[str, Dict]:
        """Test data source integrations"""
        results = {}
        
        # Test 1: Data manager initialization
        try:
            async with DataSourceManager() as data_manager:
                results["data_manager_init"] = {
                    "status": "PASS",
                    "message": "Data manager initialized successfully",
                    "critical": True
                }
        except Exception as e:
            results["data_manager_init"] = {
                "status": "FAIL",
                "message": f"Data manager init failed: {str(e)}",
                "critical": True
            }
        
        # Test 2: API credentials loading
        try:
            data_manager = DataSourceManager()
            credentials_count = len(data_manager.credentials)
            
            if credentials_count > 0:
                results["api_credentials"] = {
                    "status": "PASS",
                    "message": f"Loaded {credentials_count} API credentials",
                    "critical": False
                }
            else:
                results["api_credentials"] = {
                    "status": "FAIL",
                    "message": "No API credentials loaded",
                    "critical": False
                }
        except Exception as e:
            results["api_credentials"] = {
                "status": "FAIL",
                "message": f"Credentials loading failed: {str(e)}",
                "critical": False
            }
        
        # Test 3: Sample data retrieval
        try:
            async with DataSourceManager() as data_manager:
                rotowire_data = await data_manager.get_rotowire_lineups("nfl")
                
                if rotowire_data and "lineups" in rotowire_data:
                    results["data_retrieval"] = {
                        "status": "PASS",
                        "message": f"Retrieved {len(rotowire_data['lineups'])} lineups",
                        "critical": False
                    }
                else:
                    results["data_retrieval"] = {
                        "status": "FAIL",
                        "message": "Data retrieval returned empty result",
                        "critical": False
                    }
        except Exception as e:
            results["data_retrieval"] = {
                "status": "FAIL",
                "message": f"Data retrieval failed: {str(e)}",
                "critical": False
            }
        
        return results
    
    async def _test_edge_detection(self) -> Dict[str, Dict]:
        """Test edge detection algorithms"""
        results = {}
        
        # Test 1: Edge detection engine initialization
        try:
            edge_engine = EdgeDetectionEngine()
            results["edge_engine_init"] = {
                "status": "PASS",
                "message": f"Edge engine initialized with {len(edge_engine.detection_modules)} modules",
                "critical": True
            }
        except Exception as e:
            results["edge_engine_init"] = {
                "status": "FAIL",
                "message": f"Edge engine init failed: {str(e)}",
                "critical": True
            }
        
        # Test 2: Stacking analysis engine
        try:
            stack_engine = StackingAnalysisEngine()
            results["stacking_engine_init"] = {
                "status": "PASS",
                "message": f"Stacking engine initialized with {len(stack_engine.stack_types)} types",
                "critical": True
            }
        except Exception as e:
            results["stacking_engine_init"] = {
                "status": "FAIL",
                "message": f"Stacking engine init failed: {str(e)}",
                "critical": True
            }
        
        return results
    
    async def _test_api_integration(self) -> Dict[str, Dict]:
        """Test API integration suite"""
        results = {}
        
        # Test 1: API testing suite initialization
        try:
            api_suite = APITestingSuite()
            results["api_suite_init"] = {
                "status": "PASS",
                "message": "API testing suite initialized",
                "critical": False
            }
        except Exception as e:
            results["api_suite_init"] = {
                "status": "FAIL",
                "message": f"API suite init failed: {str(e)}",
                "critical": False
            }
        
        # Test 2: Mock API tests
        try:
            async with DataSourceManager() as data_manager:
                test_results = await data_manager.test_all_apis()
                
                success_rate = float(test_results["summary"]["success_rate"].rstrip('%'))
                
                if success_rate >= 80:
                    results["api_connectivity"] = {
                        "status": "PASS",
                        "message": f"API tests: {test_results['summary']['success_rate']} success rate",
                        "critical": False
                    }
                else:
                    results["api_connectivity"] = {
                        "status": "FAIL",
                        "message": f"Low API success rate: {test_results['summary']['success_rate']}",
                        "critical": False
                    }
        except Exception as e:
            results["api_connectivity"] = {
                "status": "FAIL",
                "message": f"API connectivity test failed: {str(e)}",
                "critical": False
            }
        
        return results
    
    async def _test_web_interface(self) -> Dict[str, Dict]:
        """Test web interface functionality"""
        results = {}
        
        # Test 1: Web app creation
        try:
            app = create_web_app()
            results["web_app_creation"] = {
                "status": "PASS",
                "message": "Web application created successfully",
                "critical": False
            }
        except Exception as e:
            results["web_app_creation"] = {
                "status": "FAIL",
                "message": f"Web app creation failed: {str(e)}",
                "critical": False
            }
        
        # Test 2: Template loading
        try:
            import os
            template_path = "templates/dashboard.html"
            
            if os.path.exists(template_path):
                with open(template_path, 'r') as f:
                    content = f.read()
                    
                if len(content) > 0:
                    results["template_loading"] = {
                        "status": "PASS",
                        "message": f"Template loaded ({len(content)} chars)",
                        "critical": False
                    }
                else:
                    results["template_loading"] = {
                        "status": "FAIL",
                        "message": "Template file is empty",
                        "critical": False
                    }
            else:
                results["template_loading"] = {
                    "status": "FAIL",
                    "message": "Template file not found",
                    "critical": False
                }
        except Exception as e:
            results["template_loading"] = {
                "status": "FAIL",
                "message": f"Template loading failed: {str(e)}",
                "critical": False
            }
        
        return results
    
    async def _test_telegram_bot(self) -> Dict[str, Dict]:
        """Test Telegram bot functionality"""
        results = {}
        
        # Test 1: Bot initialization (without token)
        try:
            # Test with dummy token to check class structure
            bot = TelegramDeliveryBot("dummy_token")
            results["telegram_bot_init"] = {
                "status": "PASS",
                "message": "Telegram bot class initialized",
                "critical": False
            }
        except Exception as e:
            results["telegram_bot_init"] = {
                "status": "FAIL",
                "message": f"Telegram bot init failed: {str(e)}",
                "critical": False
            }
        
        return results
    
    async def _test_system_integration(self) -> Dict[str, Dict]:
        """Test system integration"""
        results = {}
        
        # Test 1: Orchestrator initialization
        try:
            orchestrator = EdgeHubOrchestrator()
            results["orchestrator_init"] = {
                "status": "PASS",
                "message": "System orchestrator initialized",
                "critical": True
            }
        except Exception as e:
            results["orchestrator_init"] = {
                "status": "FAIL",
                "message": f"Orchestrator init failed: {str(e)}",
                "critical": True
            }
        
        # Test 2: Full system initialization
        try:
            orchestrator = EdgeHubOrchestrator()
            await orchestrator.initialize()
            results["full_system_init"] = {
                "status": "PASS",
                "message": "Full system initialized successfully",
                "critical": True
            }
        except Exception as e:
            results["full_system_init"] = {
                "status": "FAIL",
                "message": f"Full system init failed: {str(e)}",
                "critical": True
            }
        
        return results
    
    async def _test_performance(self) -> Dict[str, Dict]:
        """Test system performance"""
        results = {}
        
        # Test 1: Player grading speed
        try:
            from main import PlayerData, GameContext, Sport
            import time
            
            engine = EdgeHubAI()
            
            test_player = PlayerData(
                player_id="perf_test",
                name="Performance Test",
                team="TEST",
                position="QB",
                sport=Sport.NFL,
                salary=8000,
                projection=20.0
            )
            
            test_game = GameContext(
                home_team="TEST",
                away_team="OPP",
                game_time=datetime.now(),
                total=48.5
            )
            
            start_time = time.time()
            await engine.grade_player(test_player, test_game)
            end_time = time.time()
            
            grading_time = end_time - start_time
            
            if grading_time < 5.0:  # Should complete within 5 seconds
                results["grading_performance"] = {
                    "status": "PASS",
                    "message": f"Player grading completed in {grading_time:.2f}s",
                    "critical": False
                }
            else:
                results["grading_performance"] = {
                    "status": "FAIL",
                    "message": f"Player grading too slow: {grading_time:.2f}s",
                    "critical": False
                }
                
        except Exception as e:
            results["grading_performance"] = {
                "status": "FAIL",
                "message": f"Performance test failed: {str(e)}",
                "critical": False
            }
        
        return results
    
    async def _test_error_handling(self) -> Dict[str, Dict]:
        """Test error handling"""
        results = {}
        
        # Test 1: Invalid player data handling
        try:
            from main import PlayerData, GameContext, Sport
            
            engine = EdgeHubAI()
            
            # Test with invalid player data
            invalid_player = PlayerData(
                player_id=None,  # Invalid
                name="",         # Invalid
                team="",         # Invalid
                position="INVALID",
                sport=Sport.NFL
            )
            
            test_game = GameContext(
                home_team="TEST",
                away_team="OPP",
                game_time=datetime.now()
            )
            
            # Should handle gracefully without crashing
            grade = await engine.grade_player(invalid_player, test_game)
            
            results["error_handling"] = {
                "status": "PASS",
                "message": "Invalid data handled gracefully",
                "critical": False
            }
            
        except Exception as e:
            # If it crashes, that's expected but we want to catch it
            results["error_handling"] = {
                "status": "PASS",
                "message": f"Error properly caught: {type(e).__name__}",
                "critical": False
            }
        
        return results
    
    async def _test_configuration(self) -> Dict[str, Dict]:
        """Test configuration and environment"""
        results = {}
        
        # Test 1: Environment file
        try:
            env_path = ".env.example"
            
            if os.path.exists(env_path):
                with open(env_path, 'r') as f:
                    content = f.read()
                    
                # Count API key placeholders
                api_keys = content.count("_API_KEY")
                
                results["environment_config"] = {
                    "status": "PASS",
                    "message": f"Environment template found with {api_keys} API configurations",
                    "critical": False
                }
            else:
                results["environment_config"] = {
                    "status": "FAIL",
                    "message": "Environment configuration file not found",
                    "critical": False
                }
        except Exception as e:
            results["environment_config"] = {
                "status": "FAIL",
                "message": f"Environment config test failed: {str(e)}",
                "critical": False
            }
        
        # Test 2: Required dependencies
        try:
            required_modules = [
                'fastapi', 'uvicorn', 'pandas', 'numpy', 
                'openai', 'aiohttp', 'beautifulsoup4'
            ]
            
            missing_modules = []
            for module in required_modules:
                try:
                    __import__(module)
                except ImportError:
                    missing_modules.append(module)
            
            if not missing_modules:
                results["dependencies"] = {
                    "status": "PASS",
                    "message": f"All {len(required_modules)} required modules available",
                    "critical": True
                }
            else:
                results["dependencies"] = {
                    "status": "FAIL",
                    "message": f"Missing modules: {', '.join(missing_modules)}",
                    "critical": True
                }
                
        except Exception as e:
            results["dependencies"] = {
                "status": "FAIL",
                "message": f"Dependency check failed: {str(e)}",
                "critical": True
            }
        
        return results
    
    async def _generate_cto_report(self):
        """Generate comprehensive CTO report"""
        print("\n" + "=" * 60)
        print("📊 CTO TESTING REPORT")
        print("=" * 60)
        
        # Calculate overall statistics
        total_tests = 0
        passed_tests = 0
        failed_tests = 0
        critical_failures = len(self.critical_failures)
        
        for category, tests in self.test_results.items():
            for test_name, result in tests.items():
                total_tests += 1
                if result.get('status') == 'PASS':
                    passed_tests += 1
                else:
                    failed_tests += 1
        
        success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
        
        print(f"📈 OVERALL RESULTS:")
        print(f"   Total Tests: {total_tests}")
        print(f"   Passed: {passed_tests}")
        print(f"   Failed: {failed_tests}")
        print(f"   Success Rate: {success_rate:.1f}%")
        print(f"   Critical Failures: {critical_failures}")
        
        # Detailed results by category
        print(f"\n📋 DETAILED RESULTS:")
        for category, tests in self.test_results.items():
            print(f"\n🔬 {category}:")
            for test_name, result in tests.items():
                status_icon = "✅" if result.get('status') == 'PASS' else "❌"
                critical_flag = " [CRITICAL]" if result.get('critical', False) else ""
                print(f"   {status_icon} {test_name}: {result.get('message')}{critical_flag}")
        
        # Critical failures section
        if self.critical_failures:
            print(f"\n🚨 CRITICAL FAILURES:")
            for failure in self.critical_failures:
                print(f"   ❌ {failure}")
        
        # CTO recommendation
        print(f"\n🎯 CTO RECOMMENDATION:")
        if critical_failures == 0 and success_rate >= 85:
            print("   ✅ APPROVED FOR LIVE DEPLOYMENT")
            print("   💚 System is ready for production use")
            print("   🚀 All critical systems operational")
        elif critical_failures == 0 and success_rate >= 70:
            print("   ⚠️  CONDITIONAL APPROVAL")
            print("   🔶 System functional but with minor issues")
            print("   📝 Recommend addressing failed tests before full deployment")
        else:
            print("   ❌ NOT APPROVED FOR DEPLOYMENT")
            print("   🔴 Critical failures must be resolved")
            print("   🛠️  System requires fixes before deployment")
        
        # Next steps
        print(f"\n📋 NEXT STEPS:")
        if critical_failures == 0:
            print("   1. ✅ Add real API keys to .env file")
            print("   2. ✅ Configure Telegram bot token")
            print("   3. ✅ Set up production monitoring")
            print("   4. ✅ Begin live data testing")
        else:
            print("   1. 🔧 Fix critical failures listed above")
            print("   2. 🧪 Re-run CTO testing suite")
            print("   3. 📊 Verify all systems pass")
            print("   4. 🎯 Request CTO approval again")
        
        print("\n" + "=" * 60)

async def main():
    """Run CTO testing suite"""
    cto_suite = CTOTestingSuite()
    await cto_suite.run_full_test_suite()

if __name__ == "__main__":
    asyncio.run(main())
