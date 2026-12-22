from typing import Any, Dict

class ValidationError(ValueError):
    pass

def validate_address(address: str) -> str:
    if not isinstance(address, str) or not address.startswith("0x") or len(address) != 42:
        raise ValidationError(f"Invalid crypto address: {address}")
    return address

def validate_amount(amount: Any) -> float:
    try:
        parsed = float(amount)
    except (TypeError, ValueError) as exc:
        raise ValidationError(f"Invalid amount format: {amount}") from exc
    if parsed <= 0.0:
        raise ValidationError(f"Amount must be positive: {parsed}")
    return parsed

def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(payload, dict):
        raise ValidationError("Payload must be a dictionary")
    if "address" not in payload or "amount" not in payload:
        raise ValidationError("Missing required payload fields")
    
    return {
        "address": validate_address(payload["address"]),
        "amount": validate_amount(payload["amount"])
    }
