class FragrantAutoError(Exception):
    """Base exception for fragrantauto-utils."""
    pass

class ValidationError(FragrantAutoError):
    """Raised when input data validation fails."""
    def __init__(self, message: str, field: str = None):
        super().__init__(message)
        self.field = field

class CryptoDataError(FragrantAutoError):
    """Raised when cryptographic payload processing fails."""
    pass

class ConfigError(FragrantAutoError):
    """Raised for configuration and environment errors."""
    pass
