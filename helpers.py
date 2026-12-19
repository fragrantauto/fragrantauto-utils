from decimal import Decimal, ROUND_DOWN


def satoshis_to_btc(satoshis: int) -> Decimal:
    return Decimal(satoshis) / Decimal(100_000_000)


def btc_to_satoshis(btc: Decimal | str | float) -> int:
    return int(Decimal(str(btc)) * Decimal(100_000_000))


def truncate_decimal(value: Decimal, places: int = 8) -> Decimal:
    quantize_str = '0.' + '0' * places if places > 0 else '1'
    return value.quantize(Decimal(quantize_str), rounding=ROUND_DOWN)


def mask_address(address: str, visible_chars: int = 4) -> str:
    if len(address) <= visible_chars * 2:
        return address
    return f"{address[:visible_chars]}...{address[-visible_chars:]}"


def calculate_slippage(expected: Decimal, executed: Decimal) -> Decimal:
    if expected == 0:
        return Decimal('0')
    diff = abs(expected - executed)
    return (diff / expected) * Decimal('100')
