# discord.py SQLite Starter Template (2026)

Minimal production-ready Python Discord bot using slash commands, `os.getenv("TOKEN")`, and persistent SQLite storage (`/data/bot.db`).

## Quick Local Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# add your TOKEN to .env
python bot.py
```

1. Enable **Message Content Intent** under **Discord Developer Portal → Bot** if using prefix commands.
2. Generate your OAuth2 invite URL & `discord.Intents` boilerplate:
   [Discord Bot Permissions & Intents Generator](https://getdiscordbot.com/tools/discord-bot-invite-permissions-calculator/)

## Deploy 24/7 (Persistent `/data/` SQLite, No VPS)

- Compare real monthly hosting costs across Replit, Railway, Render, Fly.io, and VPS:
  [Discord Bot Hosting Cost Calculator](https://getdiscordbot.com/tools/hosting-cost-calculator/)
- Why Render/Railway wipe SQLite on deploy (and how `/data/` fixes it):
  [SQLite Persistence Guide](https://getdiscordbot.com/blog/discord-bot-sqlite-persistent-storage/)
- Run 1 Python bot 24/7 for **$4.99/mo flat** (or 3 bots for **$9.99/mo flat**) with automatic crash alerts:
  [getDiscordBot](https://getdiscordbot.com/)
