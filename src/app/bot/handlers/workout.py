from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession

from app.services.stats_service import StatsService

router = Router()


@router.message(Command("log_workout"))
async def log_workout(
    message: Message,
    session: AsyncSession,
    stats_service: StatsService,
) -> None:
    parts = (message.text or "").split()
    if len(parts) < 3:
        await message.answer("Использование: /log_workout тип минуты")
        return
    workout_type = parts[1]
    try:
        minutes = int(parts[2])
    except ValueError:
        await message.answer("Введите минуты числом.")
        return

    profile = await stats_service.get_profile(session, message.from_user.id)
    if profile is None:
        await message.answer("Сначала настройте профиль через /set_profile.")
        return

    workout_log = await stats_service.log_workout(
        session, profile, workout_type, minutes
    )
    await message.answer(
        f"{workout_type} {minutes} мин — {workout_log.burned_calories:.0f} ккал. "
        f"Дополнительно: выпейте {workout_log.extra_water_ml:.0f} мл воды."
    )
