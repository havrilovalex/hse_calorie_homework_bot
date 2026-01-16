import logging

from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery

from app.bot.states.profile import ProfileStates
from app.bot.ui import main_menu_keyboard

router = Router()
logger = logging.getLogger("app.bot")


HELP_TEXTS = {
    "set_profile": (
        "Настройка профиля:\n"
        "Введите данные по шагам — вес, рост, возраст, активность, город.\n"
        "После этого бот рассчитает нормы."
    ),
    "log_water": "Лог воды: отправьте команду /log_water <мл> (например: /log_water 300).",
    "log_food": "Лог еды: /log_food <название продукта> (например: /log_food банан).",
    "log_workout": (
        "Лог тренировки: /log_workout <тип> <минуты> "
        "(например: /log_workout бег 30)."
    ),
    "check_progress": "Прогресс: команда /check_progress показывает баланс.",
}


@router.callback_query(F.data.startswith("menu:"))
async def menu_callback(callback: CallbackQuery, state: FSMContext) -> None:
    action = callback.data.split(":", 1)[1]
    logger.info(
        "menu_action",
        extra={"data": {"action": action, "user_id": callback.from_user.id}},
    )
    await callback.answer()

    if callback.message is None:
        return

    if action == "set_profile":
        await callback.message.answer(HELP_TEXTS[action], reply_markup=main_menu_keyboard())
        await state.clear()
        await state.set_state(ProfileStates.weight)
        await callback.message.answer("Введите ваш вес (кг):")
        return

    help_text = HELP_TEXTS.get(action, "Команда недоступна.")
    await callback.message.answer(help_text, reply_markup=main_menu_keyboard())
