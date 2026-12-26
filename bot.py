import os
import sqlite3
from pathlib import Path

import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

DB_PATH = Path(os.getenv("DB_PATH", "/data/bot.db"))
DB_PATH.parent.mkdir(parents=True, exist_ok=True)


def init_db() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                user_id INTEGER NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.commit()


class StarterBot(commands.Bot):
    def __init__(self) -> None:
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self) -> None:
        init_db()
        await self.tree.sync()

    async def on_ready(self) -> None:
        print(f"Online as {self.user} (ID: {self.user.id}) — DB: {DB_PATH}")


bot = StarterBot()


@bot.tree.command(name="ping", description="Check bot latency")
async def ping(interaction: discord.Interaction) -> None:
    await interaction.response.send_message(f"Pong! {round(bot.latency * 1000)}ms")


@bot.tree.command(name="note_add", description="Save a persistent note to SQLite")
@app_commands.describe(text="The note to store")
async def note_add(interaction: discord.Interaction, text: str) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT INTO notes (user_id, content) VALUES (?, ?)",
            (interaction.user.id, text),
        )
        conn.commit()
    await interaction.response.send_message("Saved to SQLite.", ephemeral=True)


@bot.tree.command(name="note_list", description="List your last 5 saved notes")
async def note_list(interaction: discord.Interaction) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute(
            "SELECT content FROM notes WHERE user_id = ? ORDER BY rowid DESC LIMIT 5",
            (interaction.user.id,),
        ).fetchall()
    if not rows:
        await interaction.response.send_message("No notes saved yet.", ephemeral=True)
        return
    body = "\n".join(f"- {row[0]}" for row in rows)
    await interaction.response.send_message(body, ephemeral=True)


if __name__ == "__main__":
    token = os.getenv("TOKEN")
    if not token:
        raise RuntimeError("Missing TOKEN environment variable.")
    bot.run(token)
