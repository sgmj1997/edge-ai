
#!/usr/bin/env python3
"""
EDGEHUB AI™ - API Setup Helper Script
Helps you quickly set up and test API connections
"""

import os
import asyncio
import aiohttp
from typing import Dict, List, Tuple

class APISetupHelper:
    """Helper to set up and test API connections"""
    
    def __init__(self):
        self.free_apis = [
            ("Sleeper", "https://api.sleeper.app/v1/state/nfl", None),
            ("ESPN", "https://site.api.espn.com/apis/site/v2/sports/football/nfl/teams", None),
            ("OpenWeatherMap", "https://api.openweathermap.org/data/2.5/weather?q=Baltimore&appid={key}&units=imperial", "OPENWEATHER_API_KEY"),
            ("The Odds API", "https://api.theoddsapi.com/v4/sports/?apiKey={key}", "ODDS_API_KEY"),
            ("News API", "https://newsapi.org/v2/everything?q=NFL&apiKey={key}", "NEWS_API_KEY")
        ]
        
        self.paid_apis = [
            ("OpenAI", "https://api.openai.com/v1/models", "OPENAI_API_KEY"),
            ("Tomorrow.io", "https://api.tomorrow.io/v4/weather/forecast?location=baltimore&apikey={key}", "WEATHER_API_KEY"),
        ]
    
    async def test_free_apis(self) -> Dict[str, str]:
        """Test all free APIs you can access immediately"""
        print("🆓 Testing FREE APIs (No key required or using demo keys)")
        print("=" * 60)
        
        results = {}
        
        async with aiohttp.ClientSession() as session:
            for api_name, url, env_key in self.free_apis:
                try:
                    # Get API key if required
                    if env_key:
                        api_key = os.getenv(env_key, 'demo_key')
                        if api_key == 'demo_key':
                            results[api_name] = "❌ No API key - add to .env file"
                            print(f"❌ {api_name}: No API key found")
                            continue
                        test_url = url.format(key=api_key)
                    else:
                        test_url = url
                    
                    print(f"🔍 Testing {api_name}...")
                    
                    async with session.get(test_url, timeout=10) as response:
                        if response.status == 200:
                            data = await response.json()
                            results[api_name] = f"✅ Working ({response.status})"
                            print(f"✅ {api_name}: Connected successfully")
                        elif response.status == 401:
                            results[api_name] = "🔑 Invalid API key"
                            print(f"🔑 {api_name}: Invalid API key")
                        elif response.status == 429:
                            results[api_name] = "⏰ Rate limited"
                            print(f"⏰ {api_name}: Rate limited")
                        else:
                            results[api_name] = f"❌ HTTP {response.status}"
                            print(f"❌ {api_name}: HTTP {response.status}")
                            
                except asyncio.TimeoutError:
                    results[api_name] = "⏰ Timeout"
                    print(f"⏰ {api_name}: Request timeout")
                except Exception as e:
                    results[api_name] = f"❌ Error: {str(e)[:50]}"
                    print(f"❌ {api_name}: {str(e)[:50]}")
        
        return results
    
    async def test_paid_apis(self) -> Dict[str, str]:
        """Test paid APIs if keys are available"""
        print("\n💰 Testing PAID APIs (Requires valid API keys)")
        print("=" * 60)
        
        results = {}
        
        async with aiohttp.ClientSession() as session:
            for api_name, url, env_key in self.paid_apis:
                try:
                    api_key = os.getenv(env_key)
                    if not api_key or api_key == 'demo_key':
                        results[api_name] = "❌ No API key - add to .env file"
                        print(f"❌ {api_name}: No API key found")
                        continue
                    
                    print(f"🔍 Testing {api_name}...")
                    
                    if api_name == "OpenAI":
                        headers = {"Authorization": f"Bearer {api_key}"}
                        async with session.get(url, headers=headers, timeout=10) as response:
                            if response.status == 200:
                                results[api_name] = "✅ Working"
                                print(f"✅ {api_name}: Connected successfully")
                            else:
                                results[api_name] = f"❌ HTTP {response.status}"
                                print(f"❌ {api_name}: HTTP {response.status}")
                    else:
                        test_url = url.format(key=api_key)
                        async with session.get(test_url, timeout=10) as response:
                            if response.status == 200:
                                results[api_name] = "✅ Working"
                                print(f"✅ {api_name}: Connected successfully")
                            else:
                                results[api_name] = f"❌ HTTP {response.status}"
                                print(f"❌ {api_name}: HTTP {response.status}")
                                
                except Exception as e:
                    results[api_name] = f"❌ Error: {str(e)[:50]}"
                    print(f"❌ {api_name}: {str(e)[:50]}")
        
        return results
    
    def generate_env_template(self):
        """Generate a minimal .env template with working APIs"""
        print("\n📝 Generating minimal .env template...")
        
        template = """# EDGEHUB AI™ - Minimal API Configuration
# Copy this to .env and add your real API keys

# System Configuration
EDGEHUB_MODE=production
LOG_LEVEL=INFO
RUN_TESTS=false

# Telegram Bot (Optional)
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here

# FREE APIs (Get these first)
# Sleeper API (Free) - https://docs.sleeper.app/
SLEEPER_API_KEY=not_required_free_api

# The Odds API (Free tier) - https://the-odds-api.com/
ODDS_API_KEY=your_free_odds_api_key_here

# OpenWeatherMap (Free tier) - https://openweathermap.org/api
OPENWEATHER_API_KEY=your_free_weather_api_key_here

# News API (Free tier) - https://newsapi.org/
NEWS_API_KEY=your_free_news_api_key_here

# ESSENTIAL PAID APIs (Get these next)
# OpenAI API (Pay per use) - https://platform.openai.com/
OPENAI_API_KEY=your_openai_api_key_here

# Tomorrow.io Weather (Paid) - https://www.tomorrow.io/weather-api/
WEATHER_API_KEY=your_tomorrow_io_api_key_here

# Rotowire API (Paid) - Contact rotowire.com
ROTOWIRE_API_KEY=your_rotowire_api_key_here

# FantasyLabs API (Paid) - Contact fantasylabs.com
FANTASYLABS_API_KEY=your_fantasylabs_api_key_here

# SportsData.io (Free tier) - https://sportsdata.io/
SPORTSDATA_API_KEY=your_sportsdata_api_key_here

# DraftKings API (Contact for access)
DRAFTKINGS_API_KEY=your_draftkings_api_key_here

# PrizePicks (No API - uses scraping)
PRIZEPICKS_API_KEY=not_available_uses_scraping

# ADVANCED APIs (Get these later)
# Twitter API (Paid) - https://developer.twitter.com/
TWITTER_BEARER_TOKEN=your_twitter_bearer_token_here

# Reddit API (Free) - https://www.reddit.com/dev/api/
REDDIT_CLIENT_ID=your_reddit_client_id_here
REDDIT_CLIENT_SECRET=your_reddit_client_secret_here

# Pro Football Focus (Enterprise) - Contact PFF
PFF_API_KEY=your_pff_api_key_here

# NextGen Stats (Enterprise) - Contact NFL
NEXTGEN_STATS_API_KEY=your_nextgen_api_key_here
"""
        
        with open("minimal.env", "w") as f:
            f.write(template)
        
        print("✅ Created 'minimal.env' template")
        print("📋 Copy this to '.env' and add your real API keys")
    
    def show_quick_start_guide(self):
        """Show quick start guide for getting APIs"""
        print("\n🚀 QUICK START GUIDE")
        print("=" * 40)
        print()
        print("1. 🆓 GET FREE APIs FIRST (5 minutes):")
        print("   • Sleeper: https://docs.sleeper.app/ (No key needed)")
        print("   • The Odds API: https://the-odds-api.com/ (Free 500 calls/month)")
        print("   • OpenWeatherMap: https://openweathermap.org/api (Free tier)")
        print("   • News API: https://newsapi.org/ (Free tier)")
        print()
        print("2. 🔑 ESSENTIAL PAID APIs (15 minutes):")
        print("   • OpenAI: https://platform.openai.com/ ($20-50/month)")
        print("   • Tomorrow.io: https://www.tomorrow.io/weather-api/ ($20/month)")
        print()
        print("3. 💰 PROFESSIONAL APIS (Contact required):")
        print("   • Rotowire: Email support@rotowire.com ($50-100/month)")
        print("   • FantasyLabs: Email support@fantasylabs.com ($30-60/month)")
        print()
        print("4. 📝 SETUP STEPS:")
        print("   • Copy minimal.env to .env")
        print("   • Add your API keys to .env")
        print("   • Run: python setup_apis.py")
        print("   • Run: python comprehensive_api_tester.py")
        print()
        print("5. 🎯 MINIMUM FOR TESTING:")
        print("   • Sleeper API (Free)")
        print("   • The Odds API (Free tier)")
        print("   • OpenAI API ($20)")
        print("   • Total cost: ~$20/month")

async def main():
    """Run API setup helper"""
    print("🔧 EDGEHUB AI™ - API Setup Helper")
    print("=" * 50)
    
    helper = APISetupHelper()
    
    # Test free APIs
    free_results = await helper.test_free_apis()
    
    # Test paid APIs
    paid_results = await helper.test_paid_apis()
    
    # Generate summary
    print("\n📊 SUMMARY")
    print("=" * 30)
    
    working_apis = []
    failed_apis = []
    
    for api, status in {**free_results, **paid_results}.items():
        if "✅" in status:
            working_apis.append(api)
        else:
            failed_apis.append(f"{api}: {status}")
    
    print(f"✅ Working APIs: {len(working_apis)}")
    for api in working_apis:
        print(f"   • {api}")
    
    if failed_apis:
        print(f"\n❌ Need Setup: {len(failed_apis)}")
        for api in failed_apis:
            print(f"   • {api}")
    
    # Generate template
    helper.generate_env_template()
    
    # Show guide
    helper.show_quick_start_guide()
    
    print(f"\n🎯 NEXT STEPS:")
    print("1. Copy minimal.env to .env")
    print("2. Sign up for free APIs and add keys to .env")
    print("3. Run: python comprehensive_api_tester.py")
    print("4. Add paid APIs as budget allows")

if __name__ == "__main__":
    asyncio.run(main())
