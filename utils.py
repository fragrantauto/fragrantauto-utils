from typing import Any, Dict, Optional
import hashlib


def generate_nonce() -> str:
    """Generate a unique cryptographic nonce based on current timestamp."""
    import time
    return str(int(time.time() * 1000))


def hash_payload(payload: str, secret: str) -> str:
    """Generate an HMAC SHA256 signature for API authentication."""
    import hmac
    return hmac.new(
        secret.encode("utf-8"),
        payload.encode("utf-8"),
        hashlib.sha256
    ).hexdigest()


def sanitize_symbol(symbol: str) -> str:
    """Normalize trading pair symbol to standard uppercase format."""
    if not isinstance(symbol, str):
        raise TypeError("Symbol must be a string")
    return symbol.replace("/", "").replace("-", "").upper()


def format_order_response(response: Dict[str, Any]) -> Dict[str, Any]:
    """Extract and format essential fields from exchange order responses."""
    return {
        "order_id": response.get("id") or response.get("orderId"),
        "status": response.get("status", "unknown").lower(),
        "filled_qty": float(response.get("filled", 0.0)),
        "avg_price": float(response.get("price", 0.0))
    }
