import os
import telebot
import requests
from bs4 import BeautifulSoup

TOKEN = os.environ.get("BOT_TOKEN", "ضع_التوكن_هنا")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "أهلاً فيك في بوت قطرة 💧\nارسل /help لعرض الأوامر")

@bot.message_handler(commands=['help'])
def help_cmd(message):
    bot.reply_to(message, "الأوامر:\n/start - البداية\n/help - المساعدة\n/price - سعر الذهب")

@bot.message_handler(commands=['price'])
def price(message):
    try:
        r = requests.get("https://www.goldprice.org", timeout=10)
        soup = BeautifulSoup(r.text, 'html.parser')
        bot.reply_to(message, "سعر الذهب اليوم: راجع موقع goldprice.org للسعر اللحظي")
    except:
        bot.reply_to(message, "ما قدرت اجيب السعر الحين، حاول بعد شوي")

@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.reply_to(message, f"وصلتني رسالتك: {message.text}\nجرب /help")

print("Bot started...")
bot.infinity_polling()
