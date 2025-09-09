
#!/usr/bin/env python3
"""
EDGEHUB AI™ - Quick Setup Script
Get started with EDGEHUB AI™ in 5 minutes
"""

import os
import shutil

def setup_env_file():
    """Copy .env.example to .env if it doesn't exist"""
    if not os.path.exists('.env'):
        if os.path.exists('.env.example'):
            shutil.copy('.env.example', '.env')
            print("✅ Created .env file from template")
            print("📝 Edit .env file and add your API keys")
            return True
        else:
            print("❌ No .env.example found")
            return False
    else:
        print("ℹ️ .env file already exists")
        return True

def show_quick_start():
    """Show quick start instructions"""
    print("🚀 EDGEHUB AI™ - Quick Setup")
    print("=" * 40)
    print()
    
    if setup_env_file():
        print("🎯 NEXT STEPS:")
        print()
        print("1. 🆓 Get FREE API keys (5 minutes):")
        print("   • The Odds API: https://the-odds-api.com/")
        print("   • OpenWeatherMap: https://openweathermap.org/api")
        print("   • News API: https://newsapi.org/")
        print()
        print("2. 📝 Add keys to .env file:")
        print("   • Open .env in editor")
        print("   • Replace 'your_api_key_here' with real keys")
        print()
        print("3. 🧪 Test your setup:")
        print("   • Run: python setup_apis.py")
        print("   • Run: python comprehensive_api_tester.py")
        print()
        print("4. 💰 Add paid APIs as budget allows:")
        print("   • OpenAI API (~$20/month)")
        print("   • Tomorrow.io Weather (~$20/month)")
        print("   • Rotowire API (~$50-100/month)")
        print()
        print("5. 🎯 MINIMUM TO START TESTING:")
        print("   • The Odds API (Free tier)")
        print("   • OpenWeatherMap (Free tier)")
        print("   • OpenAI API ($20/month)")
        print("   • Total cost: ~$20/month")
        print()
        print("💡 TIP: Start with free APIs first, then add paid ones")
        print("📞 SUPPORT: Check API_SETUP_GUIDE.md for detailed instructions")

if __name__ == "__main__":
    show_quick_start()
