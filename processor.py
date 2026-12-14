import logging
from typing import Dict, List, Any, Optional

logger = logging.getLogger(__name__)

class CryptoProcessor:
    def __init__(self, api_key: str, endpoint: str):
        self.api_key = api_key
        self.endpoint = endpoint

    def process_market_data(self, data: List[Dict[str, Any]]) -> List[Dict[str, float]]:
        return [self._sanitize_record(r) for r in data if self._is_valid(r)]

    def _sanitize_record(self, record: Dict[str, Any]) -> Dict[str, float]:
        return {
            "price": float(record.get("p", 0.0)),
            "volume": float(record.get("v", 0.0)),
            "timestamp": float(record.get("t", 0.0))
        }

    @staticmethod
    def _is_valid(record: Dict[str, Any]) -> bool:
        required = {"p", "v", "t"}
        return all(key in record for key in required)

    def execute_trade_strategy(self, signals: List[float], threshold: float = 0.05) -> Optional[str]:
        if not signals:
            return None
        avg_signal = sum(signals) / len(signals)
        return "BUY" if avg_signal > threshold else "SELL"

def initialize_processor(config: Dict[str, str]) -> CryptoProcessor:
    if not config.get("api_key"):
        raise ValueError("missing api credentials")
    return CryptoProcessor(config["api_key"], config.get("endpoint", ""))