# Telegram-бот для воды и калорий

FastAPI + aiogram v3 бот с Postgres и режимами webhook/polling.

## Переменные окружения
Создайте `.env`:
```
BOT_TOKEN=your_telegram_bot_token
BOT_MODE=polling
WEBHOOK_URL=https://your-public-domain
WEBHOOK_PATH=/telegram/webhook
OPENWEATHER_API_KEY=your_openweather_key
DATABASE_URL=postgresql+asyncpg://bot_user:bot_password@db:5432/bot_db
```

`BOT_MODE`:
- `polling` — локальный запуск без HTTPS
- `webhook` — публичный HTTPS endpoint для Telegram

## Запуск через Docker
```
docker compose up --build
```

Для `BOT_MODE=webhook` нужен публичный HTTPS URL (например, ngrok) и значение `WEBHOOK_URL`.

## Команды бота
- `/start`
- `/set_profile`
- `/log_water <мл>`
- `/log_food <название>`
- `/log_workout <тип> <минуты>`
- `/check_progress`

## UI
Используется inline‑клавиатура: кнопки отображаются под сообщениями бота и отправляют callback‑данные.

## Тесты
```
pytest
```