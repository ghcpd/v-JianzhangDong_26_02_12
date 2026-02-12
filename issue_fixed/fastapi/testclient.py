from typing import Any

class Response:
    def __init__(self, status_code: int, data: Any = None):
        self.status_code = status_code
        self._data = data

    def json(self):
        return self._data

class TestClient:
    def __init__(self, app):
        self._app = app

    def post(self, path: str, json: dict = None):
        route = getattr(self._app, '_get_route')(path)
        if route is None:
            return Response(404)
        try:
            # detect parameter annotation and create model if needed
            import inspect
            sig = inspect.signature(route)
            params = sig.parameters
            args = []
            for name, param in params.items():
                ann = param.annotation
                if ann is inspect._empty:
                    args.append(json)
                else:
                    # if annotation has __init__ that accepts kwargs, instantiate
                    try:
                        arg = ann(**(json or {}))
                    except Exception:
                        arg = json
                    args.append(arg)
            result = route(*args)
            return Response(200, result)
        except Exception as e:
            return Response(500, {'error': str(e)})
