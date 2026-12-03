import time
import functools
import logging
from typing import Callable, Any

logger = logging.getLogger(__name__)

def retry(attempts: int = 3, delay: float = 1.0, exceptions: tuple = (Exception,)): 
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            last_ex = None
            for i in range(attempts):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_ex = e
                    logger.warning(f"attempt {i + 1} failed: {e}")
                    if i < attempts - 1:
                        time.sleep(delay)
            raise last_ex
        return wrapper
    return decorator

class NetworkProcessor:
    @retry(attempts=3, delay=2.0)
    def fetch_data(self, url: str) -> dict:
        # simulate network operation
        return {"status": "success", "url": url}