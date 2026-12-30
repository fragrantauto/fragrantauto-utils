from typing import Any, Dict

class ValidationError(Exception):
    pass

def validate_crypto_payload(data: Any) -> Dict:
    if not isinstance(data, dict):
        raise ValidationError("Payload must be a dictionary")
    
    required_keys = {"symbol", "amount", "price"}
    if not required_keys.issubset(data.keys()):
        raise ValidationError(f"Missing keys: {required_keys - data.keys()}")
    
    if not isinstance(data.get("amount"), (int, float)) or data["amount"] <= 0:
        raise ValidationError("Invalid amount value")
        
    return data

def sanitize_symbol(symbol: Any) -> str:
    if not isinstance(symbol, str) or len(symbol) < 2 or len(symbol) > 10:
        raise ValidationError("Invalid symbol format")
    return symbol.upper().strip()