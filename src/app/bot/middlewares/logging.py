import logging
from collections.abc import Awaitable, Callable

from aiogram import BaseMiddleware
from aiogram.types import Message, TelegramObject

logger = logging.getLogger("app.bot")


class BotLoggingMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict], Awaitable[object]],
        event: TelegramObject,
        data: dict,
    ) -> object:
        if isinstance(event, Message):
            logger.info(
                "incoming_message",
                extra={
                    "data": {
                        "user_id": event.from_user.id if event.from_user else None,
                        "text": (event.text or "")[:120],
                    }
                },
            )
        return await handler(event, data)
