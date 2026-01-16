from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from app.bot.handlers import food, menu, profile, progress, start, water, workout
from app.bot.middlewares.db import DbSessionMiddleware
from app.bot.middlewares.logging import BotLoggingMiddleware
from app.bot.middlewares.services import ServicesMiddleware
from app.config import Settings
from app.services import (
    FoodService,
    ProfileService,
    ProgressService,
    StatsService,
    WeatherService,
)


def create_bot(settings: Settings) -> Bot:
    return Bot(token=settings.bot_token, parse_mode="HTML")


def create_dispatcher(
    settings: Settings,
    session_factory,
    kcal_per_minute: dict[str, float],
) -> Dispatcher:
    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)

    weather_service = WeatherService(settings)
    profile_service = ProfileService(weather_service)
    food_service = FoodService(settings)
    stats_service = StatsService(kcal_per_minute)
    progress_service = ProgressService()

    dp.update.middleware(DbSessionMiddleware(session_factory))
    dp.update.middleware(BotLoggingMiddleware())
    dp.update.middleware(
        ServicesMiddleware(
            profile_service=profile_service,
            food_service=food_service,
            stats_service=stats_service,
            progress_service=progress_service,
        )
    )

    dp.include_router(start.router)
    dp.include_router(menu.router)
    dp.include_router(profile.router)
    dp.include_router(water.router)
    dp.include_router(food.router)
    dp.include_router(workout.router)
    dp.include_router(progress.router)

    return dp
