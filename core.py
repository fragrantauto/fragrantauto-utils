import time
from functools import lru_cache
from typing import Dict, List, Optional, Tuple


class CryptoPerformanceOptimizer:
    def __init__(self, cache_ttl: int = 60) -> None:
        self.cache_ttl = cache_ttl
        self._last_flush = time.monotonic()

    @lru_cache(maxsize=1024)
    def compute_weighted_average(self, prices_tuple: Tuple[Tuple[str, float], ...]) -> float:
        if not prices_tuple:
            return 0.0
        total_weight = sum(w for _, w in prices_tuple)
        if total_weight == 0:
            return 0.0
        weighted_sum = sum(p * w for p, w in prices_tuple)
        return weighted_sum / total_weight

    def batch_process_orders(self, orders: List[Dict[str, float]]) -> List[float]:
        current_time = time.monotonic()
        if current_time - self._last_flush > self.cache_ttl:
            self.compute_weighted_average.cache_clear()
            self._last_flush = current_time

        results = []
        for order in orders:
            price_data = tuple((k, float(v)) for k, v in order.items())
            res = self.compute_weighted_average(price_data)
            results.append(res)
        return results

    def optimize_orderbook(self, bids: List[List[float]], asks: List[List[float]]) -> Dict[str, List[List[float]]]:
        optimized_bids = sorted(bids, key=lambda x: x[0], reverse=True)
        optimized_asks = sorted(asks, key=lambda x: x[0])
        return {
            "bids": optimized_bids[:100],
            "asks": optimized_asks[:100]
        }
