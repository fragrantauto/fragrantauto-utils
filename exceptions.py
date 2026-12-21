class FragrantAutoError(Exception):
    """Base exception for fragrantauto-utils."""

class ExchangeConnectionError(FragrantAutoError):
    """Raised when exchange connectivity fails."""

class InsufficientBalanceError(FragrantAutoError):
    """Raised for trades exceeding wallet balance."""

class RateLimitExceededError(FragrantAutoError):
    """Raised when API rate limits are hit."""

class ValidationError(FragrantAutoError):
    """Raised for invalid crypto trade parameters."""

def handle_crypto_error(error: Exception) -> None:
    if isinstance(error, RateLimitExceededError):
        print(f"Backing off: {error}")
    elif isinstance(error, InsufficientBalanceError):
        print(f"Funding required: {error}")
    elif isinstance(error, (ExchangeConnectionError, ValidationError)):
        print(f"Critical fault: {error}")
    else:
        print(f"Unexpected error: {type(error).__name__}")