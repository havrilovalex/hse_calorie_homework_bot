from app.config import Settings
from app.integrations.openweather import OpenWeatherClient


class WeatherService:
    def __init__(self, settings: Settings):
        self._client = OpenWeatherClient(
            base_url=settings.openweather_base_url,
            api_key=settings.openweather_api_key,
        )

    async def get_temperature(self, city: str) -> float | None:
        return await self._client.get_temperature(city)
