from typing import Dict, Any

class ValidationError(Exception):
    pass

def validate_payload(data: Dict[str, Any]) -> None:
    required_fields = {'ticker', 'amount', 'side'}
    if not all(field in data for field in required_fields):
        raise ValidationError(f'Missing required fields: {required_fields}')
    if data['amount'] <= 0:
        raise ValidationError('Amount must be positive')
    if data['side'] not in {'buy', 'sell'}:
        raise ValidationError('Invalid side specified')

def process_stream(data_stream: list[Dict[str, Any]]) -> None:
    for entry in data_stream:
        try:
            validate_payload(entry)
            _execute_trade(entry)
        except ValidationError as e:
            print(f'Skipping invalid trade: {e}')
        except Exception as e:
            print(f'Unexpected error: {e}')

def _execute_trade(data: Dict[str, Any]) -> None:
    # Core trading logic placeholder
    pass