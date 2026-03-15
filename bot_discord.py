import discord
from discord.ext import commands
from openai import OpenAI
import yt_dlp
import os
import asyncio
from dotenv import load_dotenv

load_dotenv()
TOKEN_DISCORD = os.getenv('DISCORD_TOKEN')
CHAVE_OPENAI = os.getenv('OPENAI_KEY')

client_openai = OpenAI(api_key=CHAVE_OPENAI)

intents = discord.Intents.default()
intents.message_content = True  
bot = commands.Bot(command_prefix='!', intents=intents)

# --- AJUSTE NAS CONFIGURAÇÕES DE ÁUDIO ---

# Melhoramos o ytdl para pegar o melhor áudio e evitar erros de certificado
ytdl_format_options = {
    'format': 'bestaudio/best',
    'noplaylist': True,
    'nocheckcertificate': True,
    'ignoreerrors': False,
    'logtostderr': False,
    'quiet': True,
    'no_warnings': True,
    'default_search': 'auto',
    'source_address': '0.0.0.0'
}

# Adicionamos o 'before_options' para forçar o FFmpeg a reconectar se o stream cair
ffmpeg_options = {
    'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
    'options': '-vn'
}

ytdl = yt_dlp.YoutubeDL(ytdl_format_options)

filas = {}

async def tocar_proxima(ctx):
    guild_id = ctx.guild.id
    if guild_id in filas and len(filas[guild_id]) > 0:
        proxima_musica = filas[guild_id].pop(0)
        url_audio = proxima_musica['url']
        titulo = proxima_musica['title']

        def apos_musica(error):
            if error:
                print(f"Erro no player: {error}")
            coro = tocar_proxima(ctx)
            fut = asyncio.run_coroutine_threadsafe(coro, bot.loop)
            try:
                fut.result()
            except Exception as e:
                print(f"Erro ao passar para a próxima: {e}")

        # Aplicando as novas opções de reconexão aqui
        source = discord.FFmpegPCMAudio(url_audio, **ffmpeg_options)
        ctx.voice_client.play(source, after=apos_musica)
        await ctx.send(f"🎵 Tocando agora: **{titulo}**")
    else:
        # Removi o aviso de "Fila Finalizada" automático para não poluir o chat quando a música acaba normal
        pass

# --- COMANDOS ---

@bot.command()
async def play(ctx, *, busca):
    if not ctx.author.voice:
        return await ctx.send("❌ Entre em um canal de voz primeiro!")

    canal = ctx.author.voice.channel
    vc = ctx.voice_client if ctx.voice_client else await canal.connect()

    async with ctx.typing():
        try:
            # Extraindo a informação (Isso gera a URL temporária do áudio)
            if not busca.startswith("http"):
                info = ytdl.extract_info(f"ytsearch:{busca}", download=False)['entries'][0]
            else:
                info = ytdl.extract_info(busca, download=False)

            guild_id = ctx.guild.id
            if guild_id not in filas:
                filas[guild_id] = []

            filas[guild_id].append(info)

            if not vc.is_playing():
                await tocar_proxima(ctx)
            else:
                await ctx.send(f"📝 Adicionado à fila: **{info['title']}**")
                
        except Exception as e:
            await ctx.send(f"⚠️ Erro ao buscar música: {e}")

@bot.command()
async def proximo(ctx):
    if ctx.voice_client and ctx.voice_client.is_playing():
        ctx.voice_client.stop()
        await ctx.send("⏭️ Pulando...")
    else:
        await ctx.send("❌ Não há nada tocando.")

@bot.command()
async def stop(ctx):
    if ctx.guild.id in filas:
        filas[ctx.guild.id] = []
    if ctx.voice_client:
        await ctx.voice_client.disconnect()
        await ctx.send("Saindo e limpando a fila.")

bot.run(TOKEN_DISCORD)