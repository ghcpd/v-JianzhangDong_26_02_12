import httpx

async def fetch_status():
    async with httpx.AsyncClient() as client:
        response = await client.get("https://example.com")
        return response.status_code
