import decimal
import time
from typing import Any, Dict


class CryptoPrecision:
    @staticmethod
    def to_satoshis(amount: float | str) -> int:
        return int(decimal.Decimal(str(amount)) * decimal.Decimal("100000000"))

    @staticmethod
    def from_satoshis(satoshis: int) -> decimal.Decimal:
        return decimal.Decimal(satoshis) / decimal.Decimal("100000000"))


def current_timestamp_ms() -> int:
    return int(time.time() * 1000)


def sanitize_order_params(params: Dict[str, Any]) -> Dict[str, Any]:
    return {k: v for k, v in params.items() if v is not None}


def calculate_spread(bid: float, ask: float) -> decimal.Decimal:
    b = decimal.Decimal(str(bid))
    a = decimal.Decimal(str(ask))
    return (a - b) / a * decimal.Decimal("100")
