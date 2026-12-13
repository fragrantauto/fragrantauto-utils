import time
import functools
import requests
from typing import Callable, Any

def retry_network_call(retries: int = 3, delay: float = 1.0, backoff: float = 2.0) -> Callable:
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            current_delay = delay
            for attempt in range(1, retries + 1):
                try:
                    return func(*args, **kwargs)
                except (requests.ConnectionError, requests.Timeout) as e:
                    if attempt == retries:
                        raise e
                    time.sleep(current_delay)
                    current_delay *= backoff
            return func(*args, **kwargs)
        return wrapper
    return decorator

class NetworkProcessor:
    @retry_network_call(retries=3, delay=0.5)
    def fetch_exchange_rate(self, endpoint: str) -> dict:
        response = requests.get(endpoint, timeout=5)
        response.raise_for_status()
        return response.json()
