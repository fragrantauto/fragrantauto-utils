import os
import json
from typing import Any, Dict

class ConfigLoader:
    def __init__(self, defaults: Dict[str, Any] = None):
        self.config = defaults or {}

    def load_from_env(self, prefix: str = "FRAGRANT_") -> None:
        for key, value in os.environ.items():
            if key.startswith(prefix):
                clean_key = key[len(prefix):].lower()
                self.config[clean_key] = self._parse_value(value)

    def load_from_file(self, path: str) -> None:
        if os.path.exists(path):
            with open(path, "r") as f:
                self.config.update(json.load(f))

    @staticmethod
    def _parse_value(value: str) -> Any:
        if value.lower() in ("true", "false"):
            return value.lower() == "true"
        try:
            return int(value)
        except ValueError:
            try:
                return float(value)
            except ValueError:
                return value

    def get(self, key: str, default: Any = None) -> Any:
        return self.config.get(key, default)