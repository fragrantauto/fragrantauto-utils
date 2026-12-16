import time
import functools
import logging
from typing import Callable, Any

logger = logging.getLogger(__name__)

def retry_network_op(retries: int = 3, delay: float = 1.0):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            last_exception = None
            for attempt in range(retries):
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as e:
                    last_exception = e
                    logger.warning(f"attempt {attempt + 1} failed: {e}")
                    if attempt < retries - 1:
                        time.sleep(delay * (2 ** attempt))
            raise last_exception
        return wrapper
    return decorator

class NetworkProcessor:
    @retry_network_op(retries=3, delay=2.0)
    def fetch_data(self, endpoint: str):
        # simulate network operation
        if endpoint == "fail":
            raise ConnectionError("remote host unreachable")
        return {"status": "ok", "data": "sample"}