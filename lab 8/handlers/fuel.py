from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()

records = []


@router.message(Command("stats"))
async def cmd_stats(message: Message):
    if not records:
        await message.answer("Записів ще немає. Додай заправку, наприклад: 10 560 150")
        return

    total_liters = sum(item["liters"] for item in records)
    total_cost = sum(item["cost"] for item in records)
    total_km = sum(item["km"] for item in records)
    avg_consumption = (total_liters / total_km) * 100 if total_km > 0 else 0

    await message.answer(
        f"Заправок: {len(records)}\n"
        f"Усього пального: {total_liters:.1f} л\n"
        f"Усього витрачено: {total_cost:.2f} грн\n"
        f"Загальний пробіг: {total_km:.1f} км\n"
        f"Середня витрата: {avg_consumption:.2f} л/100 км"
    )


@router.message(Command("clear"))
async def cmd_clear(message: Message):
    records.clear()
    await message.answer("Усі записи заправок очищено.")


@router.message()
async def add_refuel(message: Message):
    parts = message.text.split()
    if len(parts) != 3:
        await message.answer("Напиши 3 числа через пробіл: літри сума пробіг\nПриклад: 12 650 180")
        return

    try:
        liters = float(parts[0].replace(",", "."))
        cost = float(parts[1].replace(",", "."))
        km = float(parts[2].replace(",", "."))
    except ValueError:
        await message.answer("Потрібно ввести саме числа. Приклад: 12 650 180")
        return

    if liters <= 0 or cost <= 0 or km <= 0:
        await message.answer("Усі значення мають бути більшими за нуль.")
        return

    records.append({"liters": liters, "cost": cost, "km": km})
    consumption = (liters / km) * 100

    await message.answer(
        f"Заправку збережено!\n"
        f"Пальне: {liters} л | Витрати: {cost} грн | Пробіг: {km} км\n"
        f"Витрата за поїздку: {consumption:.2f} л/100 км"
    )