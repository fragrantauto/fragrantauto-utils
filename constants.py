from typing import Final, Dict

EXCHANGE_MAPPING: Final[Dict[str, str]] = {
    'BINANCE': 'binance',
    'COINBASE': 'coinbase',
    'KRAKEN': 'kraken',
    'BYBIT': 'bybit'
}

SUPPORTED_ASSETS: Final[list[str]] = ['BTC', 'ETH', 'SOL', 'USDT', 'USDC']

RATE_LIMIT_COOLDOWN: Final[float] = 0.5
MAX_RETRIES: Final[int] = 3

precision_map: Final[Dict[str, int]] = {
    'BTC': 8,
    'ETH': 8,
    'SOL': 6,
    'USDT': 2,
    'USDC': 2
}

def get_asset_precision(asset: str) -> int:
    return precision_map.get(asset, 4)

class CryptoConfig:
    VERSION: str = "1.0.2"
    API_TIMEOUT: int = 30
    ENCODING: str = "utf-8"

DEFAULT_HEADERS: Final[Dict[str, str]] = {
    "Content-Type": "application/json",
    "User-Agent": "fragrantauto-utils/1.0.2"
}