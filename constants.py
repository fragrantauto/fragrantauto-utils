from typing import Final
from enum import Enum

class ChainID(Enum):
    MAINNET: int = 1
    BSC: int = 56
    POLYGON: int = 137

MAX_RETRIES: Final[int] = 3
CACHE_TTL: Final[int] = 300
PRECISION: Final[int] = 18

RPC_ENDPOINTS: Final[dict[ChainID, str]] = {
    ChainID.MAINNET: "https://cloudflare-eth.com",
    ChainID.BSC: "https://bsc-dataseed.binance.org",
    ChainID.POLYGON: "https://polygon-rpc.com"
}

RETRY_BACKOFF: Final[float] = 0.5
SOCKET_TIMEOUT: Final[float] = 10.0
CHUNK_SIZE: Final[int] = 1024

GAS_LIMIT_BUFFER: Final[float] = 1.2
SLIPPAGE_TOLERANCE: Final[float] = 0.005

__all__ = [
    "ChainID",
    "MAX_RETRIES",
    "CACHE_TTL",
    "PRECISION",
    "RPC_ENDPOINTS",
    "RETRY_BACKOFF",
    "SOCKET_TIMEOUT",
    "CHUNK_SIZE",
    "GAS_LIMIT_BUFFER",
    "SLIPPAGE_TOLERANCE"
]