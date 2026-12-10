import time
import functools
from typing import Callable, Any, Type

def retry_on_failure(exceptions: tuple[Type[Exception], ...], 
                     retries: int = 3, 
                     delay: float = 1.0) -> Callable:
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_exception = None
            for attempt in range(retries):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_exception = e
                    if attempt < retries - 1:
                        time.sleep(delay * (2 ** attempt))
            raise last_exception
        return wrapper
    return decorator

@retry_on_failure((ConnectionError, TimeoutError), retries=3)
def fetch_market_data(endpoint: str) -> dict:
    import requests
    response = requests.get(endpoint, timeout=10)
    response.raise_for_status()
    return response.json()