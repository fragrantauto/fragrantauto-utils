import re


def validate_ethereum_address(address: str) -> bool:
    if not isinstance(address, str):
        return False
    return bool(re.match(r"^0x[a-fA-F0-9]{40}$", address))


def validate_tx_hash(tx_hash: str) -> bool:
    if not isinstance(tx_hash, str):
        return False
    return bool(re.match(r"^0x([A-Fa-f0-9]{64})$", tx_hash))


def validate_amount(amount: str | int | float) -> bool:
    try:
        val = float(amount)
        return val > 0
    (ValueError, TypeError):
        return False


def sanitize_symbol(symbol: str) -> str:
    if not isinstance(symbol, str):
        raise ValueError("Symbol must be a string")
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", symbol).upper()
    if not cleaned:
        raise ValueError("Invalid symbol format")
    return cleaned
