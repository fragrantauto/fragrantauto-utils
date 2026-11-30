from typing import Optional

class FragrantAutoError(Exception):
    """Base exception for fragrantauto-utils."""
    pass

class CryptoProviderError(FragrantAutoError):
    """Raised when external crypto providers fail."""
    def __init__(self, message: str, provider_id: Optional[str] = None) -> None:
        super().__init__(message)
        self.provider_id = provider_id

class RateLimitError(FragrantAutoError):
    """Raised when API rate limits are exceeded."""
    def __init__(self, retry_after: int = 60) -> None:
        self.retry_after = retry_after
        super().__init__(f"Rate limit exceeded, retry after {retry_after} seconds")

class ConfigurationError(FragrantAutoError):
    """Raised when environment configuration is invalid."""
    pass

class SignatureVerificationError(FragrantAutoError):
    """Raised when transaction signature validation fails."""
    def __init__(self, key_id: str, reason: str) -> None:
        self.key_id = key_id
        self.reason = reason
        super().__init__(f"Verification failed for {key_id}: {reason}")