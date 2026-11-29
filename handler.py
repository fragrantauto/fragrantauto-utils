from typing import Dict, List, Optional
from decimal import Decimal

class CryptoDataHandler:
    def __init__(self, precision: int = 8):
        self.precision = precision

    def normalize_amount(self, amount: str) -> Decimal:
        try:
            return Decimal(amount).quantize(Decimal(f'1.{"0" * self.precision}'))
        except Exception:
            return Decimal('0')

    def format_orderbook(self, data: List[Dict]) -> List[Dict]:
        return [
            {
                "price": str(self.normalize_amount(item.get("p", "0"))),
                "quantity": str(self.normalize_amount(item.get("q", "0")))
            }
            for item in data
            if item.get("p") and item.get("q")
        ]

    def aggregate_volumes(self, trades: List[Dict]) -> Dict[str, Decimal]:
        totals: Dict[str, Decimal] = {}
        for trade in trades:
            symbol = trade.get("s", "UNKNOWN")
            qty = self.normalize_amount(trade.get("q", "0"))
            totals[symbol] = totals.get(symbol, Decimal('0')) + qty
        return totals