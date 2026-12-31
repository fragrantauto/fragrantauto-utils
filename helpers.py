import decimal
import hashlib
import hmac
import json


def decimal_to_str(val: decimal.Decimal, places: int = 8) -> str:
    quantize_str = '0.' + '0' * places if places > 0 else '1'
    return str(val.quantize(decimal.Decimal(quantize_str), rounding=decimal.ROUND_DOWN))


def generate_signature(secret: str, payload: str) -> str:
    return hmac.new(
        secret.encode('utf-8'),
        payload.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()


def safe_json_loads(raw: str) -> dict:
    try:
        return json.loads(raw)
    except (json.JSONDecodeError, TypeError):
        return {}


def format_trading_pair(base: str, quote: str, separator: str = '/') -> str:
    return f"{base.upper()}{separator}{quote.upper()}"


def satoshi_to_btc(satoshi: int) -> decimal.Decimal:
    return decimal.Decimal(satoshi) / decimal.Decimal('100000000')


def btc_to_satoshi(btc: decimal.Decimal) -> int:
    return int(btc * decimal.Decimal('100000000'))
