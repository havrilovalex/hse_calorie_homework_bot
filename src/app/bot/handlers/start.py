import logging

from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from app.bot.ui import main_menu_keyboard

router = Router()
logger = logging.getLogger("app.bot")


@router.message(CommandStart())
async def start(message: Message) -> None:
    logger.info(
        "command_start",
        extra={"data": {"user_id": message.from_user.id if message.from_user else None}},
    )
    await message.answer(
        "Привет! Я помогу рассчитать норму воды и калорий.\n"
        "Используйте /set_profile для настройки профиля.",
        reply_markup=main_menu_keyboard(),
    )
