import time
import logging
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)

def format_crypto_amount(amount: float, precision: int = 8) -> str:
    return f"{amount:.{precision}f}".rstrip('0').rstrip('.')

def retry_on_failure(retries: int = 3, delay: float = 1.0):
    def decorator(func):
        def wrapper(*args, **kwargs):
            last_ex = None
            for i in range(retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_ex = e
                    time.sleep(delay * (2 ** i))
            raise last_ex
        return wrapper
    return decorator

def sanitize_payload(data: Dict[str, Any]) -> Dict[str, Any]:
    return {k: v for k, v in data.items() if v is not None}

class CryptoHelper:
    @staticmethod
    def validate_address(address: str, chain: str) -> bool:
        if chain == "eth":
            return len(address) == 42 and address.startswith("0x")
        return len(address) > 20
