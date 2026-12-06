import json
import os
from typing import Any, Dict

class ConfigLoader:
    def __init__(self, defaults: Dict[str, Any] = None):
        self.defaults = defaults or {}

    def load(self, path: str) -> Dict[str, Any]:
        config = self.defaults.copy()
        if os.path.exists(path):
            with open(path, 'r') as f:
                try:
                    file_data = json.load(f)
                    config.update(file_data)
                except json.JSONDecodeError:
                    pass
        return config

def get_config(path: str = 'config.json') -> Dict[str, Any]:
    defaults = {
        'rpc_url': 'https://api.mainnet-beta.solana.com',
        'retry_limit': 3,
        'timeout': 30,
        'debug': False
    }
    loader = ConfigLoader(defaults=defaults)
    return loader.load(path)