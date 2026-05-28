import discord
from discord.ext import commands, tasks
from dotenv import load_dotenv
import os

load_dotenv()

TOKEN = os.getenv("TOKEN")

GUILD_ID = 1204922265247162410
VOICE_CHANNEL_ID = 1204922266547265538

intents = discord.Intents.default()
intents.guilds = True
intents.voice_states = True
intents.message_content = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

@bot.event
async def on_ready():

    print(f"Login sebagai {bot.user}")

    if not reconnect_voice.is_running():
        reconnect_voice.start()

    guild = bot.get_guild(GUILD_ID)

    if guild:

        channel = guild.get_channel(VOICE_CHANNEL_ID)

        if channel:

            vc = guild.voice_client

            if vc is None:

                try:
                    await channel.connect(reconnect=True)
                    print("Bot masuk voice channel")

                except Exception as e:
                    print(e)

@tasks.loop(seconds=30)
async def reconnect_voice():

    for guild in bot.guilds:

        channel = guild.get_channel(VOICE_CHANNEL_ID)

        if channel:

            vc = guild.voice_client

            if vc is None or not vc.is_connected():

                try:

                    await channel.connect(reconnect=True)

                    print("Reconnect berhasil")

                except Exception as e:

                    print(e)

@bot.command()
async def ping(ctx):

    await ctx.send("Pong!")

@bot.command()
async def join(ctx):

    if ctx.author.voice:

        channel = ctx.author.voice.channel

        vc = ctx.voice_client

        if vc is None:

            await channel.connect(reconnect=True)

            await ctx.send("Bot masuk voice channel")

@bot.command()
async def leave(ctx):

    if ctx.voice_client:

        await ctx.voice_client.disconnect()

        await ctx.send("Bot keluar voice channel")

@bot.event
async def on_disconnect():

    print("Bot disconnect")

@bot.event
async def on_resumed():

    print("Bot reconnect")

bot.run(TOKEN)