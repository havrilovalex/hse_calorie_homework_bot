from app.config import Settings
from app.integrations.openfoodfacts import OpenFoodFactsClient


class FoodService:
    def __init__(self, settings: Settings):
        self._client = OpenFoodFactsClient(settings.openfoodfacts_base_url)

    async def get_calories_per_100g(
        self, product_name: str
    ) -> tuple[str, float] | None:
        return await self._client.search(product_name)
