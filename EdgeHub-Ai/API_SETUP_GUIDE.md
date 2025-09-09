
# EDGEHUB AI™ - API Setup Guide

This guide will help you connect all the APIs needed for live data in EDGEHUB AI™.

## 🎯 CRITICAL APIs (GET THESE FIRST)

### 1. Sports Data APIs
- **Rotowire** - Player lineups, injury reports
  - Website: https://www.rotowire.com/api
  - Cost: ~$50-100/month
  - Essential for: Starting lineups, injury status

- **FantasyLabs** - DFS projections, ownership
  - Website: https://www.fantasylabs.com/api
  - Cost: ~$30-60/month
  - Essential for: Player projections, ownership estimates

- **SportsData.io** - Live stats, player data
  - Website: https://sportsdata.io
  - Cost: Free tier available, ~$20-50/month
  - Essential for: Real-time player stats

### 2. DFS Platform APIs
- **DraftKings** - Salary data, contest info
  - Website: https://www.draftkings.com/developers
  - Cost: Free with limits
  - Essential for: Player salaries, contest data

- **FanDuel** - Alternative DFS data
  - Website: https://www.fanduel.com/developers
  - Cost: Contact for pricing
  - Essential for: Cross-platform validation

### 3. Prop Betting APIs
- **PrizePicks** - Prop lines (requires scraping)
  - No official API - use web scraping
  - Cost: Free but need proxy rotation
  - Essential for: Prop bet lines

- **Sleeper** - Player props, fantasy data
  - Website: https://docs.sleeper.app
  - Cost: Free
  - Essential for: Additional prop data

### 4. Sportsbook Odds APIs
- **The Odds API** - Live odds from multiple books
  - Website: https://the-odds-api.com
  - Cost: Free tier (500 requests/month), $30+/month
  - Essential for: Line discrepancy detection

- **Pinnacle** - Sharp lines for comparison
  - Website: https://www.pinnacle.com/en/api
  - Cost: Contact for access
  - Essential for: Market efficiency analysis

## 🌟 HIGH-VALUE APIs

### 5. Weather APIs
- **Tomorrow.io** - Advanced weather data
  - Website: https://www.tomorrow.io/weather-api
  - Cost: Free tier, ~$20/month
  - Essential for: Game environment analysis

- **OpenWeatherMap** - Basic weather data
  - Website: https://openweathermap.org/api
  - Cost: Free tier, ~$10/month
  - Essential for: Backup weather data

### 6. News & Sentiment APIs
- **News API** - Sports news aggregation
  - Website: https://newsapi.org
  - Cost: Free tier, ~$50/month
  - Essential for: Player sentiment analysis

- **Twitter API** - Social media sentiment
  - Website: https://developer.twitter.com
  - Cost: $100/month minimum
  - Essential for: Real-time sentiment tracking

### 7. AI & Analytics APIs
- **OpenAI API** - GPT-4 analysis
  - Website: https://platform.openai.com
  - Cost: Pay per use (~$20-100/month)
  - Essential for: AI-powered player analysis

## 📊 ADVANCED APIs (OPTIONAL BUT POWERFUL)

### 8. Advanced Analytics
- **Pro Football Focus (PFF)** - Player grades
  - Website: Contact PFF directly
  - Cost: Enterprise pricing
  - Value: Elite player grading data

- **NextGen Stats** - Advanced NFL metrics
  - Website: https://www.nfl.com/stats/next-gen-stats
  - Cost: Contact NFL
  - Value: Advanced tracking data

### 9. Social Media APIs
- **Reddit API** - Community sentiment
  - Website: https://www.reddit.com/dev/api
  - Cost: Free
  - Value: Community discussion analysis

## 🚀 SETUP PRIORITY ORDER

1. **Start Here (Free/Cheap):**
   - Sleeper API (Free)
   - The Odds API (Free tier)
   - OpenWeatherMap (Free tier)
   - News API (Free tier)
   - SportsData.io (Free tier)

2. **Next Priority (Essential Paid):**
   - Rotowire API
   - FantasyLabs API
   - Tomorrow.io Weather
   - OpenAI API

3. **Advanced (High Value):**
   - Twitter API
   - PFF API
   - NextGen Stats

## 💰 ESTIMATED MONTHLY COSTS

- **Minimal Setup**: $0-50/month (Free tiers only)
- **Professional Setup**: $200-400/month (All essential APIs)
- **Enterprise Setup**: $500-1000+/month (Including PFF, NextGen)

## 🔧 SETUP INSTRUCTIONS

### Step 1: Get Free APIs First
1. Sign up for Sleeper API (Free)
2. Get The Odds API key (500 free requests/month)
3. Register for OpenWeatherMap (Free tier)
4. Get News API key (Free tier)

### Step 2: Essential Paid APIs
1. Subscribe to Rotowire API
2. Get FantasyLabs subscription
3. Upgrade The Odds API if needed
4. Set up OpenAI API account

### Step 3: Add API Keys to .env
Copy `.env.example` to `.env` and add your real API keys.

### Step 4: Test APIs
Run: `python comprehensive_api_tester.py`

## 📞 SUPPORT CONTACTS

- **Rotowire**: support@rotowire.com
- **FantasyLabs**: support@fantasylabs.com
- **The Odds API**: support@the-odds-api.com
- **OpenAI**: help.openai.com

## 🔒 SECURITY NOTES

- Never commit real API keys to git
- Use environment variables for all keys
- Rotate keys regularly
- Monitor usage to avoid overages
- Set up rate limiting to avoid bans

## 📈 SCALING TIPS

- Start with free tiers to test
- Monitor which APIs provide most value
- Consider API aggregators for efficiency
- Implement caching to reduce API calls
- Set up monitoring and alerting
