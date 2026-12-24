import re
from functools import lru_cache
from typing import Optional

ETH_ADDRESS_REGEX = re.compile(r"^0x[a-fA-F0-9]{40}$")
BTC_ADDRESS_REGEX = re.compile(r"^(bc1|[13])[a-zA-HJ-NP-Z0-9]{25,39}$")


@lru_cache(maxsize=4096)
def validate_crypto_address(address: str, currency: str) -> bool:
    if not isinstance(address, str) or not isinstance(currency, str):
        return False
    
    curr = currency.upper()
    if curr == "ETH":
        return bool(ETH_ADDRESS_REGEX.match(address))
    elif curr in ("BTC", "BITCOIN"):
        return bool(BTC_ADDRESS_REGEX.match(address))
    return False


@lru_cache(maxsize=1024)
def validate_amount(amount_str: str) -> Optional[float]:
    try:
        value = float(amount_str)
        if value <= 0:
            return None
        return value
    except (TypeError, ValueError):
        return None


def batch_validate_addresses(addresses: tuple[str, ...], currency: str) -> tuple[bool, ...]:
    return tuple(validate_crypto_address(addr, currency) for addr in addresses)
