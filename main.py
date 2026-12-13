from tkinter import Image
from PIL import Image, ImageOps
import discord
from discord.ext import commands
from model import Detect

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Zalogowaliśmy się jako {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Cześć! Jestem botem, {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def detect(ctx):
    attachments = ctx.message.attachments
    if attachments:
        for attachment in attachments:
            file_name = attachment.filename
            await attachment.save(file_name)
            await ctx.send('Zapisano plik: {file_name}')
            image = Image.open(file_name)
            result = Detect(image, "keras_model.h5", "labels.txt")
            result = result.lower()

            if result == "sparrow":
                await ctx.send(
                    "Wykryto gołębia!\n"
                    "Informacje:\n"
                    "- Często występuje w miastach.\n"
                    "- Żywi się głównie nasionami i ziarnami.\n"
                    "- Ma bardzo dobrą orientację w terenie.\n"
                    "Czym można karmić:\n"
                    "- Pszenicą\n"
                    "- Kukurydzą\n"
                    "- Grochem\n"
                    "- Nasionami słonecznika"
                )

            elif result == "pigeon":
                await ctx.send(
                    "Wykryto wróbla!\n"
                    "Informacje:\n"
                    "- Jest niewielkim ptakiem.\n"
                    "- Często mieszka w pobliżu ludzi.\n"
                    "- Żywi się nasionami oraz owadami.\n"
                    "Czym można karmić:\n"
                    "- Prosem\n"
                    "- Owsem\n"
                    "- Nasionami słonecznika\n"
                    "- Drobno rozkruszonymi, niesolonymi orzechami"
                )

    else:
        await ctx.send('Brak załącznika lub zły format załącznika')


bot.run("MTU3OTEwNjE0NTQwMDc4Mjg0OA.GM0oOa.v7Y8xE3DBwVmwc9wm97eYZeh21zkVyACsnzmWM")
