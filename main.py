import discord
from discord.ext import tasks
import os

TOKEN = os.getenv("TOKEN")

GUILD_ID = 1204922265247162410
VOICE_CHANNEL_ID = 1204922266547265538

intents = discord.Intents.default()
intents.voice_states = True
intents.guilds = True

bot = discord.Client(intents=intents)

voice_client = None


async def connect_voice():
    global voice_client

    guild = bot.get_guild(GUILD_ID)

    if guild is None:
        print("Server tidak ditemukan")
        return

    channel = guild.get_channel(VOICE_CHANNEL_ID)

    if channel is None:
        print("Voice channel tidak ditemukan")
        return

    try:
        if voice_client is None:
            voice_client = await channel.connect()
            print(f"Masuk VC: {channel.name}")

        elif not voice_client.is_connected():
            voice_client = await channel.connect()
            print(f"Reconnect VC: {channel.name}")

    except Exception as e:
        print("VC ERROR:", e)


@bot.event
async def on_ready():
    print(f"Login sebagai {bot.user}")

    await connect_voice()

    if not reconnect_vc.is_running():
        reconnect_vc.start()


@tasks.loop(seconds=20)
async def reconnect_vc():
    global voice_client

    try:
        if voice_client is None or not voice_client.is_connected():
            print("Reconnect voice...")
            await connect_voice()

    except Exception as e:
        print("Reconnect Error:", e)


bot.run(TOKEN)