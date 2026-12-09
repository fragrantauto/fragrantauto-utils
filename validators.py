import re
from typing import Pattern

ADDRESS_PATTERN: Pattern[str] = re.compile(r'^0x[a-fA-F0-9]{40}$')

def validate_eth_address(address: str) -> bool:
    """Validate ethereum address format."""
    return bool(ADDRESS_PATTERN.match(address))

def validate_amount(amount: float) -> bool:
    """Validate positive crypto transaction amount."""
    return isinstance(amount, (int, float)) and amount > 0

def validate_chain_id(chain_id: int) -> bool:
    """Validate supported evm chain identifier."""
    return isinstance(chain_id, int) and chain_id > 0

def validate_payload(data: dict) -> bool:
    """Validate structure of transaction payload."""
    required_keys = {'to', 'value', 'data'}
    return all(key in data for key in required_keys)