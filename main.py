import discord
from discord.ext import commands
import asyncio
import json
import colorama
from colorama import Fore, Style
import random

# Load Config
with open('config.json', 'r') as file:
    data = json.load(file)

token = data['token']
prefix = data['prefix']

intents = discord.Intents.all()
vortex = commands.Bot(command_prefix=prefix, intents=intents, self_bot=True)

@vortex.event
async def on_ready():
    activity = discord.Streaming(name="CrypZ On Top! | ^help", url="https://discord.gg/hdJWfpTzXm")
    await vortex.change_presence(status=discord.Status.online, activity=activity)
    print(Fore.GREEN + """
██╗░░░██╗░█████╗░██████╗░████████╗███████╗██╗░░██╗░░░███████╗██╗░░██╗███████╗
██║░░░██║██╔══██╗██╔══██╗╚══██╔══╝██╔════╝╚██╗██╔╝░░░██╔════╝╚██╗██╔╝██╔════╝
╚██╗░██╔╝██║░░██║██████╔╝░░░██║░░░█████╗░░░╚███╔╝░░░░█████╗░░░╚███╔╝░█████╗░░
░╚████╔╝░██║░░██║██╔══██╗░░░██║░░░██╔══╝░░░██╔██╗░░░░██╔══╝░░░██╔██╗░██╔══╝░░
░░╚██╔╝░░╚█████╔╝██║░░██║░░░██║░░░███████╗██╔╝╚██╗██╗███████╗██╔╝╚██╗███████╗
░░░╚═╝░░░░╚════╝░╚═╝░░╚═╝░░░╚═╝░░░╚══════╝╚═╝░░╚═╝╚═╝╚══════╝╚═╝░░╚═╝╚══════╝""")
    print(Fore.GREEN + f'+ | Logged in as {vortex.user} (ID: {vortex.user.id})')
    print(Fore.GREEN + '+ | Join our Discord: https://discord.gg/G7SXNJB6Qq')
    print('----------------------------------------------------------------')

@vortex.command()
async def ping(ctx):
    latency = vortex.latency
    await ctx.send(f'Pong! {latency*1000:.2f}ms') 

vortex_looping = False

async def send_action(ctx, command, color, wait_range=(15, 18)):
    """Fungsi umum untuk mengirim perintah dengan jeda random"""
    await ctx.send(command)
    wait_time = random.randint(wait_range[0], wait_range[1])
    print(color + f"{command} sent (Cooldown: {wait_time}s)")
    await asyncio.sleep(wait_time)

@vortex.command()
async def start(ctx):
    global vortex_looping
    if vortex_looping:
        await ctx.send('Autostart is already running.')
        return
    vortex_looping = True
    cycle_count = 0
    
    while vortex_looping:
        cycle_count += 1
        print(Fore.YELLOW + f"--- Memulai Siklus {cycle_count} ---")
        
        # --- 1. WH (owo h) ---
        if not vortex_looping: break
        await send_action(ctx, 'owo h', Fore.BLUE)
        
        # --- 2. WB (owo b) ---
        if not vortex_looping: break
        await send_action(ctx, 'owo b', Fore.MAGENTA)

        # --- 3. WCF (owo cf) ---
        if not vortex_looping: break
        await send_action(ctx, 'owo cf 100', Fore.CYAN)

        if not vortex_looping: break
        await send_action(ctx, 'owo cf 200', Fore.CYAN)

        print(Fore.GREEN + f"Siklus {cycle_count} selesai. Menunggu sebelum mulai lagi...")
        await asyncio.sleep(random.randint(5, 10))

@vortex.command()
async def stop(ctx):
    global vortex_looping
    vortex_looping = False
    await ctx.send('**Vortex Farm** has been stopped.')

vortex.run(token, bot=False)