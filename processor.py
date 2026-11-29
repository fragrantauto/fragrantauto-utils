from typing import Dict, Any

class DataProcessor:
    REQUIRED_KEYS = {'asset', 'amount', 'side'}
    VALID_SIDES = {'buy', 'sell'}

    def __init__(self, config: Dict[str, Any]):
        self.config = config

    def validate_input(self, data: Dict[str, Any]) -> bool:
        if not isinstance(data, dict):
            return False
        if not self.REQUIRED_KEYS.issubset(data.keys()):
            return False
        if data['side'] not in self.VALID_SIDES:
            return False
        if not isinstance(data['amount'], (int, float)) or data['amount'] <= 0:
            return False
        return True

    def run(self, input_stream: list):
        for entry in input_stream:
            if not self.validate_input(entry):
                continue
            self.process(entry)

    def process(self, entry: Dict[str, Any]):
        print(f"Processing {entry['side']} order for {entry['asset']}")