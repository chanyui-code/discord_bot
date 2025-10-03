import discord
from discord.ext import commands
from config import token
from logger import get_logger

logger = get_logger()

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    logger.info(f"Bot がオンラインになりました: {bot.user} ({bot.user.id})")

import bot
bot.setup(bot)

bot.run(token)