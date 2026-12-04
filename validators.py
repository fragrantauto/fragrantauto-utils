import re
from typing import Any

ADDRESS_PATTERN = re.compile(r'^0x[a-fA-F0-9]{40}$')

class CryptoValidator:
    @staticmethod
    def is_valid_address(address: Any) -> bool:
        if not isinstance(address, str):
            return False
        return bool(ADDRESS_PATTERN.match(address))

    @staticmethod
    def is_positive_amount(amount: Any) -> bool:
        try:
            val = float(amount)
            return val > 0
        except (ValueError, TypeError):
            return False

    @staticmethod
    def validate_tx_data(tx_hash: str, amount: Any) -> bool:
        if not isinstance(tx_hash, str) or len(tx_hash) != 66:
            return False
        return CryptoValidator.is_positive_amount(amount)

    @staticmethod
    def sanitize_symbol(symbol: Any) -> str:
        if not isinstance(symbol, str):
            return ''
        return re.sub(r'[^A-Z0-9]', '', symbol.upper())