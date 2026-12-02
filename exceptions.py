class FragrantAutoError(Exception):
    """Base exception for fragrantauto-utils."""

class ExchangeConnectionError(FragrantAutoError):
    """Raised when the crypto exchange API is unreachable."""

class InsufficientBalanceError(FragrantAutoError):
    """Raised when account balance is below trade requirement."""

class OrderPlacementError(FragrantAutoError):
    """Raised when an order fails to execute."""

class RateLimitExceeded(FragrantAutoError):
    """Raised when API rate limits are reached."""

class ConfigurationError(FragrantAutoError):
    """Raised for invalid user configuration inputs."""

def raise_if_invalid(condition: bool, message: str, exception_class: type = FragrantAutoError):
    if not condition:
        raise exception_class(message)