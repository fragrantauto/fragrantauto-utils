import hashlib
import hmac
import time
from typing import Dict, Any
from urllib.parse import urlencode

def generate_signature(api_secret: str, params: Dict[str, Any]) -> str:
    query_string = urlencode(sorted(params.items()))
    return hmac.new(
        api_secret.encode('utf-8'),
        query_string.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()

def format_order_payload(symbol: str, side: str, quantity: float, price: float) -> Dict[str, Any]:
    return {
        'symbol': symbol.upper(),
        'side': side.upper(),
        'type': 'LIMIT',
        'quantity': str(quantity),
        'price': str(price),
        'timestamp': int(time.time() * 1000)
    }

def validate_ticker_data(data: Dict[str, Any]) -> bool:
    required_fields = {'symbol', 'price', 'volume'}
    return all(field in data for field in required_fields)

def sanitize_crypto_amount(amount: str) -> float:
    try:
        return float(amount)
    except (ValueError, TypeError):
        return 0.0