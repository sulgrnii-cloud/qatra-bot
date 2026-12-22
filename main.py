import os, time, threading, requests, telebot
from bs4 import BeautifulSoup
from flask import Flask

TOKEN = os.environ.get("BOT_TOKEN", "")
GROUP_ID = os.environ.get("GROUP_ID", "")
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running!"

@bot.message_handler(commands=['id'])
def get_id(message):
    bot.reply_to(message, f"Chat ID: {message.chat.id}")

@bot.message_handler(commands=['start','help'])
def start(message):
    bot.reply_to(message, "بوت قاطرة 💧\nيسحب حمولات لوجي سوق وينزلها هنا كل 5 دقايق")

seen = set()

def fetch_loads():
    try:
        r = requests.get("https://logisouq.sa/loads", headers={"User-Agent":"Mozilla/5.0"}, timeout=20)
        soup = BeautifulSoup(r.text, "html.parser")
        return soup.get_text(" ", strip=True)[:3000]
    except Exception as e:
        print("fetch error", e)
        return ""

def check_loop():
    while True:
        try:
            data = fetch_loads()
            if data and data not in seen:
                seen.add(data)
                if GROUP_ID and len(seen) > 1:
                    msg = "🚛 حمولة جديدة من لوجي سوق:\n\n" + data[:2000] + "\n\n🔗 https://logisouq.sa/loads"
                    bot.send_message(GROUP_ID, msg)
        except Exception as e:
            print("loop error", e)
        time.sleep(300)

def run_bot():
    print("Bot started...")
    bot.infinity_polling()

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    threading.Thread(target=check_loop, daemon=True).start()
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
