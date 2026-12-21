class FragrantAutoError(Exception):
    """Base class for all library exceptions."""
    pass


class ProviderConnectionError(FragrantAutoError):
    """Raised when connection to RPC provider fails."""
    pass


class TransactionError(FragrantAutoError):
    """Raised when transaction building or execution fails."""
    pass


class InsufficientFundsError(TransactionError):
    """Raised when wallet balance is insufficient for gas or value."""
    pass


class GasPriceError(TransactionError):
    """Raised when gas price exceeds configured maximum."""
    pass


class ContractError(FragrantAutoError):
    """Raised during smart contract interaction failures."""
    pass


class InvalidAddressError(FragrantAutoError):
    """Raised when a provided address fails validation."""
    pass


class ConfigurationError(FragrantAutoError):
    """Raised when environment variables or config are missing."""
    pass


class SignatureError(FragrantAutoError):
    """Raised when message or transaction signing fails."""
    pass