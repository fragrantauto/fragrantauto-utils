class FragrantAutoError(Exception):
    pass


class CryptoError(FragrantAutoError):
    pass


class InsufficientFundsError(CryptoError):
    def __init__(self, required: float, available: float) -> None:
        super().__init__(f'Required {required} but only {available} available')
        self.required = required
        self.available = available


class InvalidAddressError(CryptoError):
    def __init__(self, address: str) -> None:
        super().__init__(f'Invalid crypto address: {address}')
        self.address = address


class NetworkTimeoutError(CryptoError):
    def __init__(self, endpoint: str, timeout: int) -> None:
        super().__init__(f'Timeout connecting to {endpoint} after {timeout}s')
        self.endpoint = endpoint
        self.timeout = timeout


class SignatureError(CryptoError):
    pass
