import re


def validate_ethereum_address(address: str) -> bool:
    if not isinstance(address, str):
        return False
    return bool(re.match(r"^0x[a-fA-F0-9]{40}$", address))


def validate_bitcoin_address(address: str) -> bool:
    if not isinstance(address, str):
        return False
    bTC_REGEX = r"^(bc1|[13])[a-zA-HJ-NP-Z0-9]{25,39}$"
    return bool(re.match(bTC_REGEX, address))


def validate_transaction_hash(tx_hash: str) -> bool:
    if not isinstance(tx_hash, str):
        return False
    return bool(re.match(r"^0x([A-Fa-f0-9]{64})$", tx_hash))


def validate_gwei_amount(gwei: int | float) -> bool:
    if not isinstance(gwei, (int, float)):
        return False
    return gwei >= 0
