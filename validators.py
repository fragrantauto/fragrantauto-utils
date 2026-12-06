import re

ADDRESS_PATTERN = re.compile(r'^0x[a-fA-F0-9]{40}$')

class ValidationError(Exception):
    pass

def validate_crypto_input(address: str, amount: float) -> bool:
    if not isinstance(address, str) or not ADDRESS_PATTERN.match(address):
        raise ValidationError(f'Invalid address format: {address}')
    if not isinstance(amount, (int, float)) or amount <= 0:
        raise ValidationError(f'Invalid amount: {amount}')
    return True

def validate_transaction_data(payload: dict) -> None:
    required = {'address', 'amount', 'symbol'}
    if not required.issubset(payload.keys()):
        missing = required - payload.keys()
        raise ValidationError(f'Missing required fields: {missing}')
    validate_crypto_input(payload['address'], payload['amount'])