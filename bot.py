import discord
from discord.ext import commands
import os
from keep_alive import keep_alive
from dotenv import load_dotenv

# Tải các biến môi trường từ file .env
load_dotenv()

# Cấu hình intents (quyền) cho bot
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Bot đã đăng nhập thành công với tên: {bot.user}')
    print('Bot đang chạy và sẵn sàng nhận lệnh!')

# Lệnh test thử
@bot.command()
async def ping(ctx):
    await ctx.send(f'Pong! Độ trễ của bot là {round(bot.latency * 1000)}ms')

# 1. Chạy web server ảo ngầm bên trong bot
keep_alive()

# 2. Khởi chạy bot bằng Token
TOKEN = os.getenv('DISCORD_TOKEN')
if TOKEN and TOKEN != "DÁN_TOKEN_CỦA_BẠN_VÀO_ĐÂY":
    bot.run(TOKEN)
else:
    print("LỖI: Bạn chưa điền Token cho bot. Hãy mở file .env và dán token vào nhé!")
