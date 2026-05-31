import os
import asyncio
from pyrogram import Client, filters
from google import genai
from google.genai import types

# Server ko zinda rakhne ke liye ek chhota sa web server (Render ke liye zaroori hai)
from flask import Flask
import threading
app_flask = Flask('')
@app_flask.route('/')
def home(): return "Bot is Running!"
def run_flask(): app_flask.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))

# Variables ko environment se uthana
API_ID = int(os.environ.get("API_ID"))
API_HASH = os.environ.get("API_HASH")
SESSION_STRING = os.environ.get("SESSION_STRING")
GEMINI_KEY = os.environ.get("GEMINI_KEY")

# AI Config
ai_client = genai.Client(api_key=GEMINI_KEY)

# Telegram Client setup
app = Client("my_account", api_id=API_ID, api_hash=API_HASH, session_string=SESSION_STRING)

@app.on_message(filters.private & ~filters.me)
async def chat_handler(client, message):
    if not message.text: return
    try:
        # AI ko instruction ki wo aapki tarah short Hinglish mein baat kare
        response = ai_client.models.generate_content(
            model='gemini-2.5-flash',
            contents=message.text,
            config=types.GenerateContentConfig(
                system_instruction="Aapko mere dost ko reply dena hai. Chhote aur natural tarike se Hinglish mein jawab do, zyada lamba mat khicho."
            )
        )
        await message.reply_text(response.text)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    threading.Thread(target=run_flask).start()
    print("AI Bot Starting...")
    app.run()
