class CryptoUtilsError(Exception):
    pass

class InvalidAddressError(CryptoUtilsError):
    def __init__(self, address: str, message: str = "Invalid cryptocurrency address format"):
        self.address = address
        super().__init__(f"{message}: {address}")

class UnsupportedChainError(CryptoUtilsError):
    def __init__(self, chain_id: int | str, message: str = "Unsupported blockchain network"):
        self.chain_id = chain_id
        super().__init__(f"{message}: {chain_id}")

class DecimalsError(CryptoUtilsError):
    def __init__(self, value: int | float, message: str = "Invalid token decimals conversion"):
        self.value = value
        super().__init__(f"{message}: {value}")

class SignatureVerificationError(CryptoUtilsError):
    def __init__(self, message: str = "Cryptographic signature verification failed"):
        super().__init__(message)
