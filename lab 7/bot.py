import os
from dotenv import load_dotenv
import telebot

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)


def main():
    if not TOKEN:
        raise ValueError("Не найден BOT_TOKEN в файле .env")
    print("Бот запущено...")
    bot.infinity_polling()


if __name__ == "__main__":
    main()