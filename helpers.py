import secrets
import re
from typing import Union

def validate_evm_address(address: str) -> bool:
    return bool(re.match(r"^0x[a-fA-F0-9]{40}$", address))

def format_address_display(address: str) -> str:
    if not validate_evm_address(address):
        return "Invalid Address"
    return f"{address[:6]}...{address[-4:]}"

def convert_to_base_unit(amount: Union[int, float], decimals: int = 18) -> int:
    return int(amount * (10 ** decimals))

def convert_from_base_unit(amount: int, decimals: int = 18) -> float:
    return amount / (10 ** decimals)

def generate_secure_token(length: int = 32) -> str:
    return secrets.token_hex(length // 2)

def sanitize_hex(hex_str: str) -> str:
    clean = hex_str.strip().lower()
    return clean if clean.startswith("0x") else f"0x{clean}"