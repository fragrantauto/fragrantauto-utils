from typing import Optional

class FragrantAutoError(Exception):
    """Base exception for fragrantauto-utils."""

class CryptoProviderError(FragrantAutoError):
    """Raised when a crypto provider interaction fails."""

class ValidationError(FragrantAutoError):
    """Raised when input data fails schema validation."""

class RateLimitError(FragrantAutoError):
    """Raised when API rate limits are exceeded."""

    def __init__(self, message: str, retry_after: Optional[int] = None) -> None:
        super().__init__(message)
        self.retry_after = retry_after

class InsufficientBalanceError(FragrantAutoError):
    """Raised when account balance is too low for operation."""

    def __init__(self, asset: str, required: float, actual: float) -> None:
        super().__init__(f"Insufficient {asset}: need {required}, have {actual}")
        self.asset = asset
        self.required = required
        self.actual = actual