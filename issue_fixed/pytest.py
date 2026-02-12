from contextlib import contextmanager
import asyncio

class _Mark:
    def __getattr__(self, name):
        def decorator(func):
            # no-op decorator used for marking async tests
            return func
        return decorator

mark = _Mark()

@contextmanager
def raises(exc_type):
    try:
        yield
    except Exception as e:
        if not isinstance(e, exc_type):
            raise
    else:
        raise AssertionError(f"Did not raise {exc_type}")

# helper for running async test functions from our runner
def is_coroutine_function(func):
    return asyncio.iscoroutinefunction(func)
