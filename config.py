import json
import os
from typing import Any, Dict

DEFAULT_CONFIG = {
    "rpc_url": "https://api.mainnet-beta.solana.com",
    "timeout": 30,
    "retry_limit": 3,
    "strategy": "aggressive"
}

def load_config(filepath: str = "config.json") -> Dict[str, Any]:
    config = DEFAULT_CONFIG.copy()
    if os.path.exists(filepath):
        with open(filepath, "r") as f:
            try:
                user_config = json.load(f)
                config.update(user_config)
            except json.JSONDecodeError:
                pass
    return config

class ConfigLoader:
    def __init__(self, filepath: str = "config.json"):
        self._config = load_config(filepath)

    def get(self, key: str, default: Any = None) -> Any:
        return self._config.get(key, default)

    @property
    def all(self) -> Dict[str, Any]:
        return self._config.copy()