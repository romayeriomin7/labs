import asyncio
import os

from aiogram import Bot, Dispatcher
from dotenv import load_dotenv

from handlers import fuel, start

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")


async def main():
    if not TOKEN:
        raise ValueError("Не знайдено BOT_TOKEN у файлі .env")

    bot = Bot(token=TOKEN)
    dp = Dispatcher()

    dp.include_router(start.router)
    dp.include_router(fuel.router)

    print("Бот обліку пального запущений...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())