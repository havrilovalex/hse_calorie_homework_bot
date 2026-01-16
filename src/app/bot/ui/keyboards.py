from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def main_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="👤 Профиль", callback_data="menu:set_profile")],
            [
                InlineKeyboardButton(text="💧 Вода", callback_data="menu:log_water"),
                InlineKeyboardButton(text="🍎 Еда", callback_data="menu:log_food"),
            ],
            [
                InlineKeyboardButton(
                    text="🏋️ Тренировка", callback_data="menu:log_workout"
                ),
                InlineKeyboardButton(
                    text="📊 Прогресс", callback_data="menu:check_progress"
                ),
            ],
        ]
    )
