import logging
from typing import List, Dict, Optional

class DataProcessor:
    def __init__(self, logger: logging.Logger):
        self.logger = logger

    def sanitize_order_data(self, raw_data: Dict) -> Dict:
        return {
            "symbol": str(raw_data.get("s", "")).upper(),
            "amount": float(raw_data.get("q", 0.0)),
            "price": float(raw_data.get("p", 0.0)),
            "side": str(raw_data.get("S", "BUY")).lower()
        }

    def process_batch(self, orders: List[Dict]) -> List[Dict]:
        processed = []
        for entry in orders:
            try:
                clean = self.sanitize_order_data(entry)
                if clean["amount"] > 0:
                    processed.append(clean)
            except (ValueError, TypeError) as e:
                self.logger.error(f"failed to parse order: {e}")
        return processed

    def aggregate_volumes(self, processed_orders: List[Dict]) -> Dict[str, float]:
        volumes = {}
        for order in processed_orders:
            symbol = order["symbol"]
            volumes[symbol] = volumes.get(symbol, 0.0) + order["amount"]
        return volumes