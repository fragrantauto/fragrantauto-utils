import hmac
import hashlib
import base64
from decimal import Decimal, ROUND_DOWN

def calculate_signature(secret: str, message: str) -> str:
    key = secret.encode("utf-8")
    msg = message.encode("utf-8")
    return hmac.new(key, msg, hashlib.sha256).hexdigest()

def truncate_decimal(value: Decimal, places: int = 8) -> Decimal:
    quantize_str = "0." + "0" * places if places > 0 else "1"
    return value.quantize(Decimal(quantize_str), rounding=ROUND_DOWN)

def format_satoshis(amount: Decimal) -> int:
    return int(truncate_decimal(amount, 8) * Decimal("100000000"))

def parse_units(satoshis: int) -> Decimal:
    return Decimal(satoshis) / Decimal("100000000"))

def mask_address(address: str, visible: int = 4) -> str:
    if len(address) <= visible * 2:
        return "*" * len(address)
    return f"{address[:visible]}...{address[-visible:]}"
