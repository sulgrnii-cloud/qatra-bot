import os
import threading
import telebot
from flask import Flask

TOKEN = os.environ.get("BOT_TOKEN", "")
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running!"

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "أهلاً فيك في بوت قطرة 💧\nارسل /help لعرض الأوامر")

@bot.message_handler(commands=['help'])
def help_cmd(message):
    bot.reply_to(message, "الأوامر:\n/start - البداية\n/help - المساعدة\n/price - سعر الذهب")

@bot.message_handler(commands=['price'])
def price(message):
    bot.reply_to(message, "سعر الذهب اليوم: راجع موقع goldprice.org")

@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.reply_to(message, f"وصلتني رسالتك: {message.text}\nجرب /help")

def run_bot():
    print("Bot started...")
    bot.infinity_polling()

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
