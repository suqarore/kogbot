import discord
from discord.ext import commands
import os
import config

# DB başlatma
from database.db import setup_db

intents = discord.Intents.default()
intents.members = True
intents.message_content = True
intents.reactions = True

bot = commands.Bot(command_prefix=".", intents=intents)

@bot.event
async def on_ready():
    print(f"KogBot aktif: {bot.user}")

async def load_cogs():
    for filename in os.listdir("./cogs"):
        if filename.endswith(".py") and filename != "__init__.py":
            await bot.load_extension(f"cogs.{filename[:-3]}")

@bot.event
async def setup_hook():
    # 🔒 DATABASE HER AÇILIŞTA HAZIR
    setup_db()
    print("Database hazır.")

    # 🔌 COG'LARI YÜKLE
    await load_cogs()

bot.run(config.TOKEN)