import hashlib
from decimal import Decimal
from typing import Union, List, Dict


def normalize_amount(value: Union[str, float, int], decimals: int = 18) -> int:
    multiplier = Decimal(10) ** decimals
    return int(Decimal(str(value or 0)) * multiplier)


def denormalize_amount(value: int, decimals: int = 18) -> Decimal:
    divisor = Decimal(10) ** decimals
    return Decimal(value) / divisor


def calculate_price_impact(base: Decimal, execution: Decimal)