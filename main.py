import asyncio
import random
import threading
import os
from flask import Flask
from telethon import TelegramClient
from telethon.sessions import StringSession

API_ID = int(os.environ.get("API_ID", 0))
API_HASH = os.environ.get("API_HASH", "")
SESSION_STRING = os.environ.get("SESSION_STRING", "")
BOT_USERNAME = '@PlayQuestsGoogleBot'

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running 24/7!"

def run_web():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

client = TelegramClient(StringSession(SESSION_STRING), API_ID, API_HASH)

async def click_button(bot, text_part):
    # البحث في آخر 5 رسائل لضمان إيجاد الأزرار حتى لو أُرسلت رسائل نصية بعدها
    messages = await client.get_messages(bot, limit=5)
    for msg in messages:
        if msg.buttons:
            for row in msg.buttons:
                for button in row:
                    if text_part in button.text:
                        await button.click()
                        print(f"✅ تم الضغط على: {button.text}")
                        return True
    print(f"⚠️ لم أجد الزر: {text_part}")
    return False

async def main():
    await client.start()
    print("✅ البوت اشتغل بنجاح بالتحديث الجديد!")
    
    numbers_pool = list(range(900, 1001))
    random.shuffle(numbers_pool)

    while True:
        try:
            if not numbers_pool:
                numbers_pool = list(range(900, 1001))
                random.shuffle(numbers_pool)
            
            chosen_number = numbers_pool.pop()

            # 1. الضغط على "رجوع للبطولة"
            await click_button(BOT_USERNAME, "رجوع للبطولة")
            await asyncio.sleep(4)

            # 2. الضغط على "عدد محدد مرة واحدة"
            await click_button(BOT_USERNAME, "عدد محدد مرة واحدة")
            await asyncio.sleep(4)

            # 3. الضغط على "Gossip Harbor"
            await click_button(BOT_USERNAME, "Gossip Harbor")
            await asyncio.sleep(4)

            # 4. الضغط على "djcjdcjse"
            await click_button(BOT_USERNAME, "djcjdcjse")
            await asyncio.sleep(4)

            # 5. إرسال الرقم المختار
            await client.send_message(BOT_USERNAME, str(chosen_number))
            print(f"🚀 تم إرسال الرقم: {chosen_number}")

            # الانتظار 3 دقائق و 5 ثواني
            await asyncio.sleep(185)

        except Exception as e:
            print(f"⚠️ صار خطأ بسيط: {e}، رح أرجع أحاول بعد دقيقة")
            await asyncio.sleep(60)

if __name__ == '__main__':
    threading.Thread(target=run_web, daemon=True).start()
    with client:
        client.loop.run_until_complete(main())
