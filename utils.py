import hashlib
import re
from typing import Union

ETH_ADDRESS_PATTERN = re.compile(r"^0x[a-fA-F0-9]{40}$")

def is_valid_eth_address(address: str) -> bool:
    """Validate if the string matches the Ethereum address format."""
    return bool(ETH_ADDRESS_PATTERN.match(address))

def convert_wei_to_ether(wei: int) -> float:
    """Translate a wei integer amount into a float ether value."""
    return wei / 10**18

def convert_ether_to_wei(ether: Union[int, float]) -> int:
    """Translate an ether value into its corresponding wei integer."""
    return int(ether * 10**18)

def get_sha256_hash(data: str) -> str:
    """Calculate and return the SHA256 hex digest of the input string."""
    return hashlib.sha256(data.encode("utf-8")).hexdigest()

def shorten_wallet_address(address: str, length: int = 4) -> str:
    """Create a truncated representation of a crypto wallet address."""
    if not is_valid_eth_address(address):
        raise ValueError("Invalid Ethereum address format")
    return f"{address[:length+2]}...{address[-length:]}"

def normalize_amount(amount: Union[str, float, int]) -> float:
    """Standardize various amount inputs into a single float format."""
    try:
        return float(amount)
    except (ValueError, TypeError):
        return 0.0