import discord
import os
import logging
import sys
from dotenv import load_dotenv

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('discord_bot.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

load_dotenv()

bot_token = os.getenv('DISCORD_BOT_TOKEN')
if not bot_token:
    logger.error("DISCORD_BOT_TOKENが設定されていません。.envファイルを確認してください。")
    sys.exit(1)

logger.info("Discord botを起動しています...")

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    logger.info(f'{client.user}がログインしました！')
    logger.info(f'Bot ID: {client.user.id}')
    logger.info(f'接続サーバー数: {len(client.guilds)}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    
    if message.author.bot:
        return
    
    # スレッドまたは通常のテキストチャンネルで反応
    if isinstance(message.channel, (discord.Thread, discord.TextChannel)):
        channel_type = "スレッド" if isinstance(message.channel, discord.Thread) else "チャンネル"
        logger.info(f'{channel_type} "{message.channel.name}" でメッセージを受信: {message.author.name} - "{message.content}"')
        try:
            await message.channel.send('こんにちは')
            logger.info(f'{channel_type} "{message.channel.name}" に返信しました')
        except Exception as e:
            logger.error(f'メッセージ送信エラー: {e}')

@client.event
async def on_error(event, *_args, **_kwargs):
    logger.error(f'エラーが発生しました (イベント: {event})', exc_info=True)

try:
    client.run(bot_token)
except Exception as e:
    logger.error(f'Bot実行エラー: {e}', exc_info=True)