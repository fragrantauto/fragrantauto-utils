import hashlib
import hmac
from typing import Dict, Any
from decimal import Decimal

def normalize_amount(value: Any) -> Decimal:
    return Decimal(str(value)).quantize(Decimal('1.00000000'))

def generate_signature(api_secret: str, payload: str) -> str:
    return hmac.new(
        api_secret.encode('utf-8'),
        payload.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()

def format_order_params(params: Dict[str, Any]) -> str:
    sorted_keys = sorted(params.keys())
    return '&'.join([f"{k}={params[k]}" for k in sorted_keys])

class CryptoDataProcessor:
    @staticmethod
    def sanitize_ticker(symbol: str) -> str:
        return symbol.strip().upper().replace('/', '').replace('_', '')

    @staticmethod
    def calculate_mid_price(bid: str, ask: str) -> Decimal:
        return (Decimal(bid) + Decimal(ask)) / 2

    @staticmethod
    def validate_payload(data: Dict[str, Any]) -> bool:
        required = {'symbol', 'side', 'amount', 'price'}
        return all(key in data for key in required)