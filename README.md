# Binance Spot Cloud Paper Bot

Scheduled experimental paper-trading simulator using public Binance market data.
- Runs via GitHub Actions on a 5-minute schedule (not a continuous process; runs can be delayed).
- Uses 15m and 1h EMA 50/200, RSI(14), and volume confirmation.
- Simulates a $10 portfolio, one position, 1.5% stop loss and 3% take profit.
- No Binance account connection, API key, deposit, or real orders.
- This is a rule-based experiment, not trained AI. No profit or win rate is guaranteed.

## Setup
Upload all files/folders from this ZIP into the root of your GitHub repository, preserving `.github/workflows/paper-bot.yml`. Then open Actions, enable workflows if asked, select "Binance Spot Paper Bot", and press Run workflow for the first test. Check the run logs and `state.json`.

If pushing state fails, go to Settings → Actions → General → Workflow permissions and allow read/write permissions.

`state.json` is public in a public repository but contains simulated values only. Never upload API keys, passwords, or private information. Do not connect real funds to this project.
