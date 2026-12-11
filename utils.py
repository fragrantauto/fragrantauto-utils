from typing import List, Dict, Optional
import hashlib
import hmac

def calculate_signature(secret: str, message: str) -> str:
    """Generates an HMAC-SHA256 signature for API requests."""
    return hmac.new(
        secret.encode(),
        message.encode(),
        hashlib.sha256
    ).hexdigest()

def format_order_params(params: Dict[str, str]) -> str:
    """Sorts and formats parameters into a query string."""
    return "&".join([f"{k}={v}" for k, v in sorted(params.items())])

def validate_ticker(ticker: str, allowed_markets: List[str]) -> bool:
    """Checks if the ticker exists in the allowed market list."""
    return ticker.upper() in [m.upper() for m in allowed_markets]

def calculate_fee(amount: float, rate: float = 0.001) -> float:
    """Computes trade execution fee based on percentage rate."""
    return round(amount * rate, 8)

def parse_price_impact(current: float, target: float) -> Optional[float]:
    """Calculates slippage percentage between current and target prices."""
    if current <= 0:
        return None
    return ((target - current) / current) * 100