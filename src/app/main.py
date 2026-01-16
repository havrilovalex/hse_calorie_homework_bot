import asyncio
import contextlib

from fastapi import FastAPI, Request
from aiogram.types import Update

from app.bot.dispatcher import create_bot, create_dispatcher
from app.config import get_settings
from app.db.session import create_session_factory
from app.endpoints import health_router
from app.logging_config import configure_logging

configure_logging()
settings = get_settings()
session_factory = create_session_factory(settings)

kcal_per_minute = {
    "running": 10.0,
    "jogging": 9.0,
    "cycling": 8.0,
    "swimming": 9.0,
    "walking": 4.0,
    "gym": 6.0,
    "yoga": 3.0,
    "default": 6.0,
}

bot = create_bot(settings)
dp = create_dispatcher(settings, session_factory, kcal_per_minute)

app = FastAPI(title=settings.app_name)
app.include_router(health_router)
polling_task: asyncio.Task | None = None


@app.on_event("startup")
async def on_startup() -> None:
    global polling_task
    if settings.bot_mode == "polling":
        await bot.delete_webhook(drop_pending_updates=True)
        polling_task = asyncio.create_task(
            dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
        )
        return

    if not settings.webhook_url:
        raise RuntimeError("WEBHOOK_URL is required when BOT_MODE=webhook")
    await bot.set_webhook(
        url=f"{settings.webhook_url}{settings.webhook_path}",
        secret_token=settings.webhook_secret_token,
    )


@app.on_event("shutdown")
async def on_shutdown() -> None:
    if polling_task is not None:
        polling_task.cancel()
        with contextlib.suppress(asyncio.CancelledError):
            await polling_task
    await bot.session.close()


@app.post(settings.webhook_path)
async def telegram_webhook(request: Request) -> dict:
    payload = await request.json()
    update = Update.model_validate(payload)
    await dp.feed_update(bot, update)
    return {"ok": True}
