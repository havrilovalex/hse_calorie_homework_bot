from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession

from app.bot.states.food import FoodStates
from app.services.food_service import FoodService
from app.services.stats_service import StatsService

router = Router()


@router.message(Command("log_food"))
async def log_food(
    message: Message,
    state: FSMContext,
    food_service: FoodService,
) -> None:
    parts = (message.text or "").split(maxsplit=1)
    if len(parts) < 2:
        await message.answer("Использование: /log_food название_продукта")
        return
    product_name = parts[1].strip()
    result = await food_service.get_calories_per_100g(product_name)
    if result is None:
        await message.answer("Не удалось найти продукт. Попробуйте другое название.")
        return
    display_name, calories = result
    await state.update_data(
        product_name=display_name, calories_per_100g=calories
    )
    await state.set_state(FoodStates.grams)
    await message.answer(
        f"{display_name} — {calories:.0f} ккал на 100 г. Сколько грамм вы съели?"
    )


@router.message(FoodStates.grams)
async def log_food_grams(
    message: Message,
    state: FSMContext,
    session: AsyncSession,
    stats_service: StatsService,
) -> None:
    try:
        grams = float(message.text)
    except (TypeError, ValueError):
        await message.answer("Введите количество грамм числом.")
        return
    data = await state.get_data()
    calories_per_100g = float(data["calories_per_100g"])
    calories = calories_per_100g * grams / 100
    profile = await stats_service.get_profile(session, message.from_user.id)
    if profile is None:
        await message.answer("Сначала настройте профиль через /set_profile.")
        await state.clear()
        return
    await stats_service.log_food(
        session,
        profile,
        data["product_name"],
        grams,
        calories,
    )
    await state.clear()
    await message.answer(f"Записано: {calories:.0f} ккал.")
