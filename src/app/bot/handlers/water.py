from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession

from app.services.stats_service import StatsService

router = Router()


@router.message(Command("log_water"))
async def log_water(
    message: Message,
    session: AsyncSession,
    stats_service: StatsService,
) -> None:
    parts = (message.text or "").split(maxsplit=1)
    if len(parts) < 2:
        await message.answer("Использование: /log_water мл")
        return
    try:
        amount = float(parts[1])
    except ValueError:
        await message.answer("Введите число мл.")
        return

    profile = await stats_service.get_profile(session, message.from_user.id)
    if profile is None:
        await message.answer("Сначала настройте профиль через /set_profile.")
        return

    stats = await stats_service.log_water(session, profile, amount)
    remaining = max(profile.water_goal - stats.logged_water_ml, 0)
    await message.answer(
        f"Записано: {amount:.0f} мл. Осталось {remaining:.0f} мл до нормы."
    )
