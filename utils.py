from decimal import Decimal
from typing import Union


def satoshis_to_btc(satoshis: int) -> Decimal:
    return Decimal(satoshis) / Decimal(100_000_000)


def btc_to_satoshis(btc: Union[str, float, Decimal]) -> int:
    return int(Decimal(str(btc)) * Decimal(100_000_000))


def calculate_price_change(open_price: Union[str, float, Decimal], close_price: Union[str, float, Decimal]) -> Decimal:
    open_dec = Decimal(str(open_price))
    close_dec = Decimal(str(close_price))
    if open_dec == 0:
        return Decimal(0)
    return ((close_dec - open_dec) / open_dec) * Decimal(100)


def format_crypto_amount(amount: Union[str, float, Decimal], decimals: int = 8) -> str:
    dec = Decimal(str(amount))
    return f"{dec:.{decimals}f}"


def mask_address(address: str, visible_chars: int = 4) -> str:
    if len(address) <= visible_chars * 2:
        return address
    return f"{address[:visible_chars]}...{address[-visible_chars:]}"
