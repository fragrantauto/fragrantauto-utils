import json
import os
from typing import Any, Dict

DEFAULT_CONFIG = {
    "rpc_url": "https://mainnet.infura.io/v3/",
    "timeout": 30,
    "retry_attempts": 3,
    "log_level": "INFO"
}

class ConfigLoader:
    def __init__(self, filepath: str = "config.json"):
        self.filepath = filepath
        self.data = self._load()

    def _load(self) -> Dict[str, Any]:
        if not os.path.exists(self.filepath):
            return DEFAULT_CONFIG
        with open(self.filepath, "r") as f:
            try:
                user_config = json.load(f)
                return {**DEFAULT_CONFIG, **user_config}
            except json.JSONDecodeError:
                return DEFAULT_CONFIG

    def get(self, key: str, default: Any = None) -> Any:
        return self.data.get(key, default)

    def save(self) -> None:
        with open(self.filepath, "w") as f:
            json.dump(self.data, f, indent=4)