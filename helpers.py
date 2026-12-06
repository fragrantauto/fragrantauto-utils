import functools
from typing import Callable, Any
import time

CACHE_TTL = 300
_cache = {}

def memoize_crypto_data(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        key = (func.__name__, args, frozenset(kwargs.items()))
        now = time.time()
        if key in _cache:
            val, expiry = _cache[key]
            if now < expiry:
                return val
        result = func(*args, **kwargs)
        _cache[key] = (result, now + CACHE_TTL)
        return result
    return wrapper

def batch_process_signatures(data: list) -> list:
    if not data:
        return []
    return [process_single(item) for item in data]

def process_single(item: dict) -> dict:
    item.update({"processed": True, "ts": time.time_ns()})
    return item

def clear_cache() -> None:
    _cache.clear()