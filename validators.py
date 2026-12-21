from typing import Any, Dict

def validate_crypto_payload(data: Dict[str, Any]) -> bool:
    required = {'symbol', 'amount', 'price'}
    if not all(k in data for k in required):
        return False
    if not isinstance(data['amount'], (int, float)) or data['amount'] <= 0:
        return False
    if not isinstance(data['price'], (int, float)) or data['price'] <= 0:
        return False
    return isinstance(data['symbol'], str) and len(data['symbol']) > 0

class ValidationError(Exception):
    pass

def process_input(data: Dict[str, Any]) -> None:
    if not validate_crypto_payload(data):
        raise ValidationError(f"Invalid crypto payload: {data}")