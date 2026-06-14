import telebot
import os

TOKEN = os.getenv("8934840770:AAF5wpXxlasIUEcYdGeU3ftAYZlqhATofco")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Я бот аналитик ЧМ-2026. Напиши /today")

@bot.message_handler(commands=['today'])
def today(message):
    bot.send_message(message.chat.id, """
📅 Матчи дня

🇩🇪 Германия — 🇪🇨 Эквадор
🇫🇷 Франция — 🇸🇳 Сенегал

📊 Анализ:
- фавориты сильнее
- ожидается 2–3 гола
- возможны карточки
""")

bot.polling()
