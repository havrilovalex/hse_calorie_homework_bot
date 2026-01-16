from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession

from app.services.progress_service import ProgressService

router = Router()


@router.message(Command("check_progress"))
async def check_progress(
    message: Message,
    session: AsyncSession,
    progress_service: ProgressService,
) -> None:
    progress = await progress_service.get_progress(session, message.from_user.id)
    if progress is None:
        await message.answer("Сначала настройте профиль через /set_profile.")
        return
    await message.answer(
        "📊 Прогресс:\n"
        "Вода:\n"
        f"- Выпито: {progress.water_logged_ml:.0f} мл из {progress.water_goal_ml:.0f} мл.\n"
        f"- Осталось: {progress.water_remaining_ml:.0f} мл.\n\n"
        "Калории:\n"
        f"- Потреблено: {progress.calories_logged:.0f} ккал из {progress.calorie_goal:.0f} ккал.\n"
        f"- Сожжено: {progress.calories_burned:.0f} ккал.\n"
        f"- Баланс: {progress.calories_balance:.0f} ккал."
    )
