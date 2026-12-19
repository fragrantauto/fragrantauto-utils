import logging
import sys
from typing import Optional

class FragrantLogger:
    """Centralized logging utility for fragrantauto-utils."""

    def __init__(self, name: str, level: int = logging.INFO) -> None:
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)
        self._setup_handler()

    def _setup_handler(self) -> None:
        """Configure stream handler for stdout."""
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)

    def info(self, msg: str) -> None:
        """Log info level message."""
        self.logger.info(msg)

    def error(self, msg: str, exc: Optional[Exception] = None) -> None:
        """Log error level message with optional exception."""
        if exc:
            self.logger.error(f"{msg}: {exc}", exc_info=True)
        else:
            self.logger.error(msg)

def get_logger(name: str) -> FragrantLogger:
    """Factory function for logger instances."""
    return FragrantLogger(name)