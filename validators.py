import re

ETH_ADDRESS_REGEX = re.compile(r"^0x[a-fA-F0-9]{40}$")
BTC_ADDRESS_REGEX = re.compile(r"^(1|3|bc1)[a-km-zA-HJ-NP-Z1-9]{25,62}$")

def validate_eth_address(address: str) -> bool:
    if not isinstance(address, str):
        return False
    return bool(ETH_ADDRESS_REGEX.match(address))

def validate_btc_address(address: str) -> bool:
    if not isinstance(address, str):
        return False
    return bool(BTC_ADDRESS_REGEX.match(address))

def validate_amount(amount: str | float | int) -> bool:
    try:
        val = float(amount)
        return val > 0
    except (ValueError, TypeError):
        return False

def sanitize_symbol(symbol: str) -> str:
    if not isinstance(symbol, str):
        raise ValueError("Symbol must be a string")
    cleaned = symbol.strip().upper()
    if not re.match(r"^[A-Z0-9-]{2,15}$", cleaned):
        raise ValueError(f"Invalid crypto symbol format: {symbol}")
    return cleaned
