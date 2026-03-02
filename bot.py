from pyrogram import Client, filters
import os

# --- CONFIGURATION ---
API_ID = 39625265
API_HASH = "cb2d3da4115e3d00d1172abe77ed0140"
BOT_TOKEN = "8749385106:AAFM8esN-vIcJqqlZ5J8ACFIgRHHd3ukD9g"

app = Client("video_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@app.on_message(filters.video | filters.document)
async def get_link(client, message):
    file_id = message.video.file_id if message.video else message.document.file_id
    # Link format (Koyeb URL ရလာတဲ့အခါ ဒီနေရာမှာ ပြန်ပြင်ပါမယ်)
    await message.reply_text(f"✅ File ID ရပါပြီ:\n`{file_id}`")

if __name__ == "__main__":
    app.run()

