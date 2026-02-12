# Minimal FastAPI shim for tests
from typing import Callable

class FastAPI:
    def __init__(self):
        self._routes = {}

    def post(self, path: str):
        def decorator(func: Callable):
            self._routes[path] = func
            return func
        return decorator

    def _get_route(self, path: str):
        return self._routes.get(path)

# expose 'app' behavior via this class; TestClient will import fastapi.testclient.TestClient
