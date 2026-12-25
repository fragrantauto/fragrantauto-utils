import re


def validate_eth_address(address: str) -> bool:
    if not isinstance(address, str) or not address:
        return False
    pattern = r"^(0x)?[0-9a-fA-F]{40}$"
    return bool(re.match(pattern, address))


def validate_private_key(key: str) -> bool:
    if not isinstance(key, str) or not key:
        return False
    clean = key[2:] if key.startswith("0x") else key
    return bool(re.match(r"^[0-9a-fA-F]{64}$", clean))


def validate_tx_hash(tx_hash: str) -> bool:
    if not isinstance(tx_hash, str) or not tx_hash:
        return False
    clean = tx_hash[2:] if tx_hash.startswith("0x") else tx_hash
    return bool(re.match(r"^[0-9a-fA-F]{64}$", clean))


def validate_mnemonic(phrase: str) -> bool:
    if not isinstance(phrase, str) or not phrase.strip():
        return False
    words = phrase.strip().split()
    return len(words) in {12, 15, 18, 21, 24}