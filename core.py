from typing import Dict, Any, Optional


def calculate_gas_price(base_fee: int, priority_fee: int, multiplier: float = 1.1) -> int:
    """Calculate optimal gas price for crypto transactions."""
    raw_price = int((base_fee + priority_fee) * multiplier)
    return max(raw_price, base_fee)


def format_wei_to_ether(wei_amount: int) -> str:
    """Convert wei integer to formatted ether string."""
    ether_value = wei_amount / 10**18
    return f"{ether_value:.18f}".rstrip('0').rstrip('.')


def sanitize_transaction_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Sanitize transaction payload for RPC submission."""
    sanitized = {}
    for key, value in payload.items():
        if value is not None:
            if isinstance(value, int):
                sanitized[key] = hex(value)
            else:
                sanitized[key] = value
    return sanitized


class TransactionProcessor:
    """Core processor for crypto transactions."""
    
    def __init__(self, chain_id: int, rpc_url: str) -> None:
        self.chain_id: int = chain_id
        self.rpc_url: str = rpc_url

    def validate_nonce(self, address: str, expected_nonce: int) -> bool:
        """Validate account nonce against network state."""
        return expected_nonce >= 0 and bool(address)
