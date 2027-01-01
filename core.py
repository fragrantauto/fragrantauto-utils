import hashlib
from functools import lru_cache
from typing import List, Optional


class Transaction:
    __slots__ = ('sender', 'recipient', 'amount', 'nonce', '_hash')

    def __init__(self, sender: str, recipient: str, amount: float, nonce: int):
        self.sender = sender
        self.recipient = recipient
        self.amount = amount
        self.nonce = nonce
        self._hash: Optional[str] = None

    @property
    def hash(self) -> str:
        if self._hash is None:
            data = f"{self.sender}{self.recipient}{self.amount}{self.nonce}"
            self._hash = hashlib.sha256(data.encode()).hexdigest()
        return self._hash


class BlockchainOptimizer:
    @staticmethod
    @lru_cache(maxsize=4096)
    def is_valid_address(address: str) -> bool:
        return address.startswith("0x") and len(address) == 42

    def filter_and_hash(self, txs: List[Transaction]) -> List[str]:
        return [
            tx.hash for tx in txs
            if self.is_valid_address(tx.sender) and self.is_valid_address(tx.recipient)
        ]

    def get_batch_volume(self, txs: List[Transaction]) -> float:
        return sum(tx.amount for tx in txs)