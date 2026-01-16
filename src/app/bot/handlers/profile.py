import logging

from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession

from app.bot.states.profile import ProfileStates
from app.bot.ui import main_menu_keyboard
from app.schemas.profile import ProfileInput
from app.services.profile_service import ProfileService

router = Router()
logger = logging.getLogger("app.bot")


@router.message(Command("set_profile"))
async def set_profile(message: Message, state: FSMContext) -> None:
    logger.info(
        "command_set_profile",
        extra={"data": {"user_id": message.from_user.id if message.from_user else None}},
    )
    await state.clear()
    await state.set_state(ProfileStates.weight)
    await message.answer("Введите ваш вес (кг):")


@router.message(ProfileStates.weight)
async def profile_weight(message: Message, state: FSMContext) -> None:
    logger.info(
        "profile_weight_input",
        extra={"data": {"text": (message.text or "")[:50]}},
    )
    try:
        weight = float(message.text)
    except (TypeError, ValueError):
        await message.answer("Введите число для веса (кг).")
        return
    await state.update_data(weight=weight)
    await state.set_state(ProfileStates.height)
    await message.answer("Введите ваш рост (см):")


@router.message(ProfileStates.height)
async def profile_height(message: Message, state: FSMContext) -> None:
    logger.info(
        "profile_height_input",
        extra={"data": {"text": (message.text or "")[:50]}},
    )
    try:
        height = float(message.text)
    except (TypeError, ValueError):
        await message.answer("Введите число для роста (см).")
        return
    await state.update_data(height=height)
    await state.set_state(ProfileStates.age)
    await message.answer("Введите ваш возраст:")


@router.message(ProfileStates.age)
async def profile_age(message: Message, state: FSMContext) -> None:
    logger.info(
        "profile_age_input",
        extra={"data": {"text": (message.text or "")[:50]}},
    )
    try:
        age = int(message.text)
    except (TypeError, ValueError):
        await message.answer("Введите число для возраста.")
        return
    await state.update_data(age=age)
    await state.set_state(ProfileStates.activity)
    await message.answer("Сколько минут активности у вас в день?")


@router.message(ProfileStates.activity)
async def profile_activity(message: Message, state: FSMContext) -> None:
    logger.info(
        "profile_activity_input",
        extra={"data": {"text": (message.text or "")[:50]}},
    )
    try:
        activity = int(message.text)
    except (TypeError, ValueError):
        await message.answer("Введите число минут активности.")
        return
    await state.update_data(activity_minutes=activity)
    await state.set_state(ProfileStates.city)
    await message.answer("В каком городе вы находитесь?")


@router.message(ProfileStates.city)
async def profile_city(message: Message, state: FSMContext) -> None:
    logger.info(
        "profile_city_input",
        extra={"data": {"text": (message.text or "")[:50]}},
    )
    city = (message.text or "").strip()
    if not city:
        await message.answer("Введите название города.")
        return
    await state.update_data(city=city)
    await state.set_state(ProfileStates.calorie_goal)
    await message.answer(
        "Введите цель калорий (ккал) или напишите 'skip' для расчёта:"
    )


@router.message(ProfileStates.calorie_goal)
async def profile_calorie_goal(
    message: Message,
    state: FSMContext,
    session: AsyncSession,
    profile_service: ProfileService,
) -> None:
    raw = (message.text or "").strip().lower()
    logger.info(
        "profile_calorie_goal_input",
        extra={"data": {"text": raw}},
    )
    calorie_goal = None
    if raw not in {"skip", "нет", "no", "-"}:
        try:
            calorie_goal = float(raw)
        except ValueError:
            await message.answer("Введите число калорий или 'skip'.")
            return

    data = await state.get_data()
    profile_input = ProfileInput(
        weight=data["weight"],
        height=data["height"],
        age=data["age"],
        activity_minutes=data["activity_minutes"],
        city=data["city"],
        calorie_goal=calorie_goal,
    )
    profile = await profile_service.upsert_profile(
        session, message.from_user.id, profile_input
    )
    await state.clear()
    await message.answer(
        "Профиль сохранён.\n"
        f"Норма воды: {profile.water_goal:.0f} мл\n"
        f"Норма калорий: {profile.calorie_goal:.0f} ккал",
        reply_markup=main_menu_keyboard(),
    )
