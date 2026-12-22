from typing import Any, Dict

def validate_crypto_payload(data: Any) -> None:
    if not isinstance(data, dict):
        raise ValueError("invalid payload format: dictionary expected")
    
    required = {"symbol": str, "amount": (int, float), "side": str}
    for key, expected_type in required.items():
        if key not in data:
            raise KeyError(f"missing required field: {key}")
        if not isinstance(data[key], expected_type):
            raise TypeError(f"incorrect type for {key}: expected {expected_type}")

def validate_market_order(payload: Dict[str, Any]) -> bool:
    if payload["amount"] <= 0:
        return False
    if payload["side"] not in ("buy", "sell"):
        return False
    return True

def sanitize_input(raw_input: str) -> str:
    return raw_input.strip().upper()