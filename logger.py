import logging
import sys
from typing import Optional

class CryptoLogger:
    def __init__(self, name: str = 'fragrantauto', level: int = logging.INFO):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)
        self._setup_handler()

    def _setup_handler(self) -> None:
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            '%(asctime)s | %(levelname)s | %(name)s | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        handler.setFormatter(formatter)
        if not self.logger.handlers:
            self.logger.addHandler(handler)

    def info(self, msg: str) -> None:
        self.logger.info(msg)

    def error(self, msg: str, exc: Optional[Exception] = None) -> None:
        if exc:
            self.logger.error(f'{msg}: {str(exc)}')
        else:
            self.logger.error(msg)

def get_logger(name: str = 'fragrantauto') -> logging.Logger:
    return CryptoLogger(name).logger