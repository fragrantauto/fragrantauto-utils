class FragrantAutoError(Exception):
    """Base exception for fragrantauto-utils."""

class ExchangeConnectionError(FragrantAutoError):
    """Raised when the crypto exchange is unreachable."""

class InsufficientBalanceError(FragrantAutoError):
    """Raised when wallet balance is below threshold."""

class ValidationError(FragrantAutoError):
    """Raised for malformed crypto asset data."""

class RateLimitError(FragrantAutoError):
    """Raised when API rate limits are exceeded."""

def handle_crypto_error(err: Exception) -> None:
    if isinstance(err, (ExchangeConnectionError, RateLimitError)):
        raise ConnectionRefusedError(f"Network constraint: {err}")
    if isinstance(err, InsufficientBalanceError):
        raise ValueError(f"Funds unavailable: {err}")
    if isinstance(err, ValidationError):
        raise TypeError(f"Invalid asset format: {err}")
    raise FragrantAutoError(f"Unexpected system failure: {err}")