import random
import discord
from discord.ext import commands
from discord import app_commands

TOKEN = "MTUwNjcwODI4NDg4NTcwMDYzMQ.GNUhRo.WYGTeFbI13BW0aPWfyybTIx8Kvun3IUtt3uzWE"

# Intents
intents = discord.Intents.default()
intents.message_content = True
intents.members = True  # kell az üdvözlő üzenethez

bot = commands.Bot(command_prefix="!", intents=intents)

# =========================
# BOT ELINDULÁSA
# =========================
@bot.event
async def on_ready():
    print(f"{bot.user} elindult!")

    try:
        synced = await bot.tree.sync()
        print(f"{len(synced)} slash parancs szinkronizálva.")
    except Exception as e:
        print(e)

# =========================
# ÜDVÖZLŐ ÜZENET
# =========================
@bot.event
async def on_member_join(member):
    # Az első szöveges csatorna, ahová írhat
    channel = member.guild.system_channel

    if channel is not None:
        await channel.send(
            f"🎉 Üdv a szerveren, {member.mention}! Jó szórakozást!"
        )

# =========================
# /ping
# =========================
@bot.tree.command(name="ping", description="Megnézi a bot késleltetését.")
async def ping(interaction: discord.Interaction):
    latency = round(bot.latency * 1000)
    await interaction.response.send_message(f"🏓 Pong! {latency} ms")

# =========================
# /hello
# =========================
@bot.tree.command(name="hello", description="Köszön a bot.")
async def hello(interaction: discord.Interaction):
    await interaction.response.send_message(
        f"Szia {interaction.user.mention}! 👋"
    )

# =========================
# /dice
# =========================
@bot.tree.command(name="dice", description="Dob egy 1 és 6 közötti számot.")
async def dice(interaction: discord.Interaction):
    number = random.randint(1, 6)
    await interaction.response.send_message(f"🎲 Dobás eredménye: {number}")

# =========================
# BOT INDÍTÁSA
# =========================
bot.run(MTUwNjcwODI4NDg4NTcwMDYzMQ.GNUhRo.WYGTeFbI13BW0aPWfyybTIx8Kvun3IUtt3uzWE)