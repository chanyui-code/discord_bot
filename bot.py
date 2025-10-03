import discord
from discord.ext import commands
from config import token, introductionChannel
import random
from logger import get_logger

logger = get_logger()

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

def roll_dice():
    return [random.randint(1, 6) for _ in range(3)]

def get_role_and_multiplier(dice):
    dice.sort()

    # しょんべん確率
    if random.random() < 0.02:
        return "しょんべん", -1
    
    # ピンゾロ
    if dice == [1, 1, 1]:
        return "ピンゾロ", 5
    
    # ぞろ目(2～6)
    if dice[0] == dice[1] == dice[2]:
        return f"{dice[0]}ゾロ", 3
    
    # シゴロ
    if dice == [4, 5, 6]:
        return "シゴロ", 2
    
    # 目あり
    if dice[0] == dice[1]:
        return f"{dice[2]}の目", dice[2]
    if dice[1] == dice[2]:
        return f"{dice[0]}の目", dice[0]
    
    return None, None

@bot.command()
async def chinchiro(ctx):
    
bot.run(token)




