# Minimal httpx AsyncClient shim for tests. The tests patch AsyncClient.get anyway.
class AsyncClient:
    async def __aenter__(self):
        return self
    async def __aexit__(self, exc_type, exc, tb):
        return False
    async def get(self, url: str):
        class Resp:
            def __init__(self):
                self.status_code = 200
        return Resp()
