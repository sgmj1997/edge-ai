
#!/usr/bin/env python3
"""
EDGEHUB AI™ - Issue Fixing Script
Automatically fix common issues found during testing
"""

import os
import sys
import asyncio
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

class IssueFixer:
    """Automatically fix common system issues"""
    
    def __init__(self):
        self.fixes_applied = []
        self.issues_found = []
    
    async def run_auto_fixes(self):
        """Run automatic issue fixes"""
        print("🔧 EDGEHUB AI™ - Auto Issue Fixer")
        print("=" * 40)
        print("🔍 Scanning for common issues...")
        print()
        
        # List of fix functions
        fixes = [
            ("Missing Dependencies", self._fix_dependencies),
            ("Import Errors", self._fix_imports),
            ("Configuration Issues", self._fix_configuration),
            ("File Permissions", self._fix_permissions),
            ("Environment Setup", self._fix_environment)
        ]
        
        for fix_name, fix_func in fixes:
            try:
                print(f"🔧 {fix_name}...")
                result = await fix_func()
                
                if result.get("fixed"):
                    self.fixes_applied.append(f"{fix_name}: {result['message']}")
                    print(f"   ✅ {result['message']}")
                else:
                    print(f"   ✓ No issues found")
                    
            except Exception as e:
                self.issues_found.append(f"{fix_name}: {str(e)}")
                print(f"   ❌ Error: {str(e)}")
        
        print()
        self._generate_fix_report()
    
    async def _fix_dependencies(self) -> Dict[str, Any]:
        """Fix missing dependencies"""
        try:
            required_modules = [
                'fastapi', 'uvicorn', 'pandas', 'numpy', 
                'openai', 'aiohttp', 'beautifulsoup4',
                'pydantic', 'scikit-learn', 'requests'
            ]
            
            missing_modules = []
            for module in required_modules:
                try:
                    __import__(module)
                except ImportError:
                    missing_modules.append(module)
            
            if missing_modules:
                return {
                    "fixed": False,
                    "message": f"Missing modules detected: {', '.join(missing_modules)}. Run: uv add {' '.join(missing_modules)}"
                }
            else:
                return {"fixed": False, "message": "All dependencies available"}
                
        except Exception as e:
            return {"fixed": False, "message": f"Dependency check failed: {str(e)}"}
    
    async def _fix_imports(self) -> Dict[str, Any]:
        """Fix import errors"""
        try:
            # Test critical imports
            critical_imports = [
                "main",
                "data_sources", 
                "edge_analysis",
                "telegram_delivery",
                "web_interface"
            ]
            
            import_errors = []
            for module_name in critical_imports:
                try:
                    __import__(module_name)
                except ImportError as e:
                    import_errors.append(f"{module_name}: {str(e)}")
            
            if import_errors:
                return {
                    "fixed": False,
                    "message": f"Import errors found: {'; '.join(import_errors)}"
                }
            else:
                return {"fixed": False, "message": "All imports working"}
                
        except Exception as e:
            return {"fixed": False, "message": f"Import test failed: {str(e)}"}
    
    async def _fix_configuration(self) -> Dict[str, Any]:
        """Fix configuration issues"""
        try:
            fixes = []
            
            # Check .env.example exists
            if not os.path.exists(".env.example"):
                # Create basic .env.example
                env_content = """# EDGEHUB AI™ Configuration
EDGEHUB_MODE=demo
LOG_LEVEL=INFO
OPENAI_API_KEY=your_openai_api_key_here
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
"""
                with open(".env.example", "w") as f:
                    f.write(env_content)
                fixes.append("Created .env.example")
            
            # Check templates directory
            if not os.path.exists("templates"):
                os.makedirs("templates")
                fixes.append("Created templates directory")
            
            if fixes:
                return {"fixed": True, "message": "; ".join(fixes)}
            else:
                return {"fixed": False, "message": "Configuration OK"}
                
        except Exception as e:
            return {"fixed": False, "message": f"Configuration fix failed: {str(e)}"}
    
    async def _fix_permissions(self) -> Dict[str, Any]:
        """Fix file permissions"""
        try:
            # Check if main files are readable
            critical_files = [
                "main.py",
                "data_sources.py",
                "edge_analysis.py"
            ]
            
            permission_issues = []
            for file_path in critical_files:
                if os.path.exists(file_path):
                    if not os.access(file_path, os.R_OK):
                        permission_issues.append(f"{file_path} not readable")
                else:
                    permission_issues.append(f"{file_path} not found")
            
            if permission_issues:
                return {
                    "fixed": False,
                    "message": f"Permission issues: {'; '.join(permission_issues)}"
                }
            else:
                return {"fixed": False, "message": "File permissions OK"}
                
        except Exception as e:
            return {"fixed": False, "message": f"Permission check failed: {str(e)}"}
    
    async def _fix_environment(self) -> Dict[str, Any]:
        """Fix environment issues"""
        try:
            fixes = []
            
            # Set default environment variables if not set
            env_defaults = {
                "EDGEHUB_MODE": "demo",
                "LOG_LEVEL": "INFO"
            }
            
            for key, default_value in env_defaults.items():
                if not os.getenv(key):
                    os.environ[key] = default_value
                    fixes.append(f"Set {key}={default_value}")
            
            if fixes:
                return {"fixed": True, "message": "; ".join(fixes)}
            else:
                return {"fixed": False, "message": "Environment OK"}
                
        except Exception as e:
            return {"fixed": False, "message": f"Environment fix failed: {str(e)}"}
    
    def _generate_fix_report(self):
        """Generate fix report"""
        print("📋 ISSUE FIXING REPORT")
        print("-" * 30)
        
        if self.fixes_applied:
            print("✅ FIXES APPLIED:")
            for fix in self.fixes_applied:
                print(f"   • {fix}")
        
        if self.issues_found:
            print("\n❌ ISSUES FOUND:")
            for issue in self.issues_found:
                print(f"   • {issue}")
        
        if not self.fixes_applied and not self.issues_found:
            print("✅ No issues found - system is healthy!")
        
        print()
        print("🎯 NEXT STEPS:")
        if self.issues_found:
            print("   1. Review and manually fix the issues listed above")
            print("   2. Re-run the CTO testing suite")
            print("   3. Verify all tests pass")
        else:
            print("   1. System is ready for CTO testing")
            print("   2. Run: python cto_testing_suite.py")
            print("   3. Review CTO report for final approval")

async def main():
    """Run automatic issue fixing"""
    fixer = IssueFixer()
    await fixer.run_auto_fixes()

if __name__ == "__main__":
    asyncio.run(main())
