import httpx


class OpenWeatherClient:
    def __init__(self, base_url: str, api_key: str):
        self._base_url = base_url
        self._api_key = api_key

    async def get_temperature(self, city: str) -> float | None:
        params = {"q": city, "appid": self._api_key, "units": "metric"}
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(self._base_url, params=params)
        if response.status_code != 200:
            return None
        data = response.json()
        main = data.get("main") or {}
        temp = main.get("temp")
        return float(temp) if temp is not None else None
