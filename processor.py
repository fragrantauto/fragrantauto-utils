from typing import List, Dict, Optional
from decimal import Decimal, ROUND_HALF_UP

def calculate_order_metrics(prices: List[str], volumes: List[str]) -> Dict[str, str]:
    if len(prices) != len(volumes):
        raise ValueError("Mismatched input length")
    
    total_value = sum(Decimal(p) * Decimal(v) for p, v in zip(prices, volumes))
    total_volume = sum(Decimal(v) for v in volumes)
    
    avg_price = total_value / total_volume if total_volume > 0 else Decimal("0")
    
    return {
        "volume": str(total_volume.quantize(Decimal("0.0001"))),
        "vwap": str(avg_price.quantize(Decimal("0.00000001"))),
        "notional": str(total_value.quantize(Decimal("0.01")))
    }

def sanitize_ticker(symbol: str) -> str:
    return symbol.strip().upper().replace("/", "_")

def format_crypto_amount(amount: float, precision: int = 8) -> str:
    fmt = f"{{:.{precision}f}}"
    return fmt.format(amount).rstrip("0").rstrip(".")

def validate_transaction_flow(payload: Optional[Dict]) -> bool:
    required_keys = {"symbol", "side", "quantity"}
    if not payload:
        return False
    return required_keys.issubset(payload.keys())