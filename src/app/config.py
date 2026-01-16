from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    app_name: str = "telegram-water-calorie-bot"
    env: str = "local"

    bot_token: str
    bot_mode: str = "webhook"
    webhook_url: str | None = None
    webhook_path: str = "/telegram/webhook"
    webhook_secret_token: str | None = None

    database_url: str

    openweather_api_key: str
    openweather_base_url: str = "https://api.openweathermap.org/data/2.5/weather"
    openfoodfacts_base_url: str = (
        "https://world.openfoodfacts.org/cgi/search.pl"
    )


def get_settings() -> Settings:
    return Settings()
