import httpx


class OpenFoodFactsClient:
    def __init__(self, base_url: str):
        self._base_url = base_url

    async def search(self, product_name: str) -> tuple[str, float] | None:
        params = {"action": "process", "search_terms": product_name, "json": "true"}
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(self._base_url, params=params)
        if response.status_code != 200:
            return None
        data = response.json()
        products = data.get("products") or []
        if not products:
            return None
        product = products[0]
        name = product.get("product_name") or product_name
        nutriments = product.get("nutriments") or {}
        calories = nutriments.get("energy-kcal_100g")
        if calories is None:
            return None
        return name, float(calories)
