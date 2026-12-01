from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "Привіт! Я бот для обліку витрат пального.\n\n"
        "Як записати заправку:\n"
        "Надішли через пробіл: літри сума пробіг\n"
        "Приклад: 12.5 700 185\n\n"
        "Команди:\n"
        "/stats — загальна статистика\n"
        "/clear — очистити записи\n"
        "/help — інструкція"
    )


@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "Введи 3 числа через пробіл: літри, вартість у грн і пробіг у км.\n"
        "Приклад: 10 560 150\n"
        "Щоб подивитися підсумок — натисни /stats."
    )