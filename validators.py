import time
import functools
import logging
from typing import Callable, Any

logger = logging.getLogger(__name__)

def with_retry(retries: int = 3, delay: float = 1.0, backoff: float = 2.0):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            local_delay = delay
            for attempt in range(retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == retries - 1:
                        logger.error(f"failed after {retries} attempts: {e}")
                        raise
                    time.sleep(local_delay)
                    local_delay *= backoff
            return None
        return wrapper
    return decorator

def validate_network_response(response: dict) -> bool:
    if not response or "error" in response:
        return False
    return True