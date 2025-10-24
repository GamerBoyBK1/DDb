import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True
intents.members = True  # For moderation features

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")
    await load_cogs()
    print("🧩 All cogs loaded successfully!")

async def load_cogs():
    for filename in os.listdir("./cogs"):
        if filename.endswith(".py"):
            await bot.load_extension(f"cogs.{filename[:-3]}")

@bot.command()
@commands.is_owner()
async def reload(ctx):
    """Reload all cogs (owner only)"""
    await load_cogs()
    await ctx.send("♻️ All cogs reloaded successfully!")

bot.run("YOUR_BOT_TOKEN_HERE")
