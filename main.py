import discord
from discord.ext import commands
import os
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='/', intents=intents)

  

@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Olá! eu sou um bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)


@bot.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    await ctx.send(f'{member.name} joined {discord.utils.format_dt(member.joined_at)}')

@bot.command()
async def meme(ctx):
    with open('images/mem1.jpg', 'rb') as f:
        listas = os.listdir('images')
        imagemselecionada = random.choice(listas)
        with open(F'images/{imagemselecionada}""rb') as F:
            picture = discord.File(f)
    # Podemos então enviar esse arquivo como um parâmetro
    await ctx.send(file=picture)

@bot.command()
async def reciclar(ctx):
    ideias = [
        "voce pode separar o lixo na sua casa e depois reciclar em um lugar certo",
        "evitar jogar residuos em privadas ou pias para evitar entupimento",
        "jogar lixo no seu lugar especifico"
    ]
    frase_escolhida = random.choice(ideias)

    await ctx.send(frase_escolhida)



bot.run("TOKEN")
