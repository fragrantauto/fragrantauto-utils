from typing import Any, Dict, Optional

class ValidationError(Exception):
    pass

def validate_order_data(data: Dict[str, Any]) -> bool:
    required_keys = {'symbol', 'side', 'quantity', 'price'}
    if not all(k in data for k in required_keys):
        raise ValidationError('missing required keys')
    
    if not isinstance(data['quantity'], (int, float)) or data['quantity'] <= 0:
        raise ValidationError('invalid quantity')
        
    if not isinstance(data['price'], (int, float)) or data['price'] <= 0:
        raise ValidationError('invalid price')
        
    if data['side'] not in {'buy', 'sell'}:
        raise ValidationError('invalid side')
        
    return True

def validate_api_response(response: Optional[Dict[str, Any]]) -> bool:
    if not response or not isinstance(response, dict):
        raise ValidationError('malformed api response')
        
    if 'error' in response:
        raise ValidationError(f"api error: {response['error']}")
        
    return True