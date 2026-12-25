class FragrantAutoError(Exception):
    """Base class for all library exceptions."""
    pass


class ConfigurationError(FragrantAutoError):
    """Raised when there is a misconfiguration."""
    pass


class NetworkError(FragrantAutoError):
    """Base class for network-related errors."""
    pass


class APIResponseError(NetworkError):
    """Raised when the API returns an error response."""
    def __init__(self, message, status_code=None, response_body=None):
        super().__init__(message)
        self.status_code = status_code
        self.response_body = response_body


class ValidationError(FragrantAutoError):
    """Raised when input validation fails."""
    pass


class InvalidAddressError(ValidationError):
    """Raised when a crypto address format is invalid."""
    pass


class TransactionError(FragrantAutoError):
    """Base class for blockchain transaction errors."""
    pass


class InsufficientFundsError(TransactionError):
    """Raised when balance is too low for operation."""
    pass


class NonceTooLowError(TransactionError):
    """Raised when the transaction nonce is already used."""
    pass


class GasPriceTooHighError(TransactionError):
    """Raised when calculated gas price exceeds threshold."""
    pass