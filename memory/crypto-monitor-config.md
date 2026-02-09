# Crypto/Metals Market Monitor Configuration

## Active Cron Jobs (4 total)

### 1. Hourly Market Monitor (24/7)
- **Schedule:** Every hour
- **Purpose:** Continuous market monitoring
- **Triggers:** >3% movements or critical levels
- **Critical Levels:**
  - BTC: $68K - $75K
  - Gold: $4500 - $5000
  - Silver: $70 - $85

### 2. Morning Market Briefing
- **Schedule:** Daily at 08:00 (Europe/Sofia)
- **Purpose:** Morning analysis and daily preparation
- **Content:** Current prices, yesterday changes, support/resistance, trend analysis

### 3. Evening Market Summary
- **Schedule:** Daily at 20:00 (Europe/Sofia)
- **Purpose:** End of day summary
- **Content:** Final prices, significant movements, breakouts/rejections

### 4. Quick Market Alerts
- **Schedule:** Every 30 minutes between 08:00-22:00 (Europe/Sofia)
- **Purpose:** Immediate alerts on significant movements
- **Triggers:** >2% movements in last 30 minutes or critical levels reached
- **Note:** Only alerts when significant changes occur (no spam)

## Monitored Assets
- **Bitcoin (BTC)** - Current: $70,558
- **Gold (XAU)** - Current: $4,960.19
- **Silver (XAG)** - Current: $77.463

## Data Sources
- CoinGecko API (primary)
- Alternative sources available (CoinMarketCap, live charts)

## Signal Philosophy
- **Always:** Technical signals only
- **Never:** Financial advice
- **Always:** Include risk warnings
- **Always:** Specify entry/exit zones, not exact prices

## User Preferences
- **Language:** Bulgarian
- **Notification Channel:** Telegram (User ID: 6358268423)
- **Content Focus:** Signals for BTC, Gold, Silver
- **YouTube Channel:** @AISTUDIO-fj2ql (AI technology focus)

## Risk Management Rules
- Maximum 5-10% portfolio allocation per asset
- Always use stop-loss strategies
- Never invest more than you can afford to lose
- Daily limit on notifications to prevent spam