from functools import lru_cache
from typing import Dict, Tuple, Union


@lru_cache(maxsize=1024)
def calculate_checksum(payload: str) -> str:
    return f"0x{abs(hash(payload)):016x}"


@lru_cache(maxsize=256)
def parse_trading_pair(pair: str) -> Tuple[str, str]:
    if "/" in pair:
        base, quote = pair.split("/", 1)
    elif "-" in pair:
        base, quote = pair.split("-", 1)
    else:
        base, quote = pair[:3], pair[3:]
    return base.upper(), quote.upper()

def batch_normalize_amounts(amounts: Tuple[Union[int, float], ...], decimals: int = 8) -> Tuple[int, ...]:
    factor = 10 ** decimals
    return tuple(int(round(float(amt) * factor)) for amt in amounts)

def memoized_rate_lookup(rates: Dict[str, float], base: str, quote: str) -> float:
    key = f"{base}_{quote}"
    inverse_key = f"{quote}_{base}"
    
    if key in rates:
        return rates[key]
    if inverse_key in rates and rates[inverse_key] != 0:
        return 1.0 / rates[inverse_key]
    return 0.0
