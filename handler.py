import logging
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

class ValidationError(Exception):
    pass

def validate_tx(tx: Dict[str, Any]) -> bool:
    required = {'hash', 'sender', 'recipient', 'amount'}
    if not all(k in tx for k in required):
        return False
    if not isinstance(tx['amount'], (int, float)) or tx['amount'] <= 0:
        return False
    if not isinstance(tx['hash'], str) or len(tx['hash']) != 64:
        return False
    return True

def process_transactions(transactions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    valid_txs = []
    for tx in transactions:
        try:
            if not validate_tx(tx):
                logger.warning(f"Invalid transaction structure: {tx.get('hash', 'unknown')}")
                continue
            valid_txs.append(tx)
        except Exception as e:
            logger.error(f"Error processing transaction: {e}")
    return valid_txs

def handle_block(block_data: Dict[str, Any]) -> List[Dict[str, Any]]:
    if 'transactions' not in block_data or not isinstance(block_data['transactions'], list):
        raise ValidationError("Invalid block format: missing transactions")
    return process_transactions(block_data['transactions'])
