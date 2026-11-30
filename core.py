import hashlib
import hmac
import time
from decimal import Decimal
from typing import Any, Dict

def generate_signature(api_secret: str, payload: str) -> str:
    return hmac.new(
        api_secret.encode('utf-8'),
        payload.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()

def normalize_amount(amount: float | str, precision: int = 8) -> Decimal:
    return Decimal(str(amount)).quantize(Decimal(f"1.{'0' * precision}"))

def get_timestamp_ms() -> int:
    return int(time.time() * 1000)

def format_order_payload(symbol: str, side: str, qty: float, price: float) -> Dict[str, Any]:
    return {
        'symbol': symbol.upper(),
        'side': side.upper(),
        'type': 'LIMIT',
        'quantity': str(normalize_amount(qty)),
        'price': str(normalize_amount(price)),
        'timestamp': get_timestamp_ms()
    }

def validate_response(response: Dict[str, Any]) -> bool:
    return response.get('status') == 'success' or 'error' not in response