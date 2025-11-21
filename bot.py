import discord
from discord.ext import commands
import os
from model import get_class
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

IMAGE_DIR = "images"
os.makedirs(IMAGE_DIR,exist_ok=True)#klasör yoksa oluştur

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_path = os.path.join(IMAGE_DIR,file_name)
            await attachment.save(file_path)
            await ctx.send(f"{file_name} görseliniz başarılı şekilde şuraya {file_path} kaydoldu")
            try:
                class_name, skor = get_class(image = file_path)
                await ctx.send(f"görselinizin {skor} ihtimali ile {class_name} dir")
                if class_name == "ets2":
                    await ctx.send("kamyon sürme oyunu")
                elif class_name == "NoImnotaHuman":
                    await ctx.send("korku")
                elif class_name == "warthunder":
                    await ctx.send("pay to win")
                elif class_name == "Arenabreakoutinfinite":
                    await ctx.send("RPG")
                elif class_name == "ageofhistory3":
                    await ctx.send("strateji")
                elif class_name == "ranchsimulator":
                    await ctx.send("tarla")
            except Exception as e:
                await ctx.send(f"şuanda sistemde bir hata var {e}")




    else:
        await ctx.send("görsel yok")
    








bot.run("")