class FragrantAutoError(Exception):
    """Base exception for fragrantauto-utils."""


class DataProcessingError(FragrantAutoError):
    """Raised when input data format is invalid."""


class ExchangeConnectionError(FragrantAutoError):
    """Raised when exchange API requests fail."""


class ValidationError(FragrantAutoError):
    """Raised when cryptographic data schema fails validation."""


def raise_if_invalid(condition: bool, message: str) -> None:
    if condition:
        raise ValidationError(message)


def handle_exchange_error(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            raise ExchangeConnectionError(f"Failed during execution: {e}") from e
    return wrapper