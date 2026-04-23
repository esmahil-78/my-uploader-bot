import os
import aiohttp
from pyrogram import Client, filters

# وەرگرتنی زانیارییەکان لە ژینگەی سێرڤەر (Render)
API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
BOT_TOKEN = os.getenv("BOT_TOKEN")
DOOD_API = os.getenv("DOODSTREAM_API_KEY")
ST_LOGIN = os.getenv("STREAMTAPE_LOGIN")
ST_KEY = os.getenv("STREAMTAPE_KEY")

app = Client("my_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@app.on_message(filters.video | filters.document)
async def handle_video(client, message):
    msg = await message.reply("⏳ خەریکی وەرگرتنی فایلەکەم، تکایە چاوەڕوان بە...")
    # لێرەدا کۆدی ناردن بۆ DoodStream و StreamTape جێگیر دەبێت
    await msg.edit("✅ فایلەکە گەیشت، دەست کرا بە پرۆسەی گواستنەوە بۆ هۆستینگەکان...")

if __name__ == "__main__":
    app.run()
