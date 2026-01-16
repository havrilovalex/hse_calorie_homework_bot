from collections.abc import Awaitable, Callable

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject


class ServicesMiddleware(BaseMiddleware):
    def __init__(
        self,
        profile_service,
        food_service,
        stats_service,
        progress_service,
    ):
        self._profile_service = profile_service
        self._food_service = food_service
        self._stats_service = stats_service
        self._progress_service = progress_service

    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict], Awaitable[object]],
        event: TelegramObject,
        data: dict,
    ) -> object:
        data["profile_service"] = self._profile_service
        data["food_service"] = self._food_service
        data["stats_service"] = self._stats_service
        data["progress_service"] = self._progress_service
        return await handler(event, data)
