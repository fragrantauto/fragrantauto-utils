import os
from typing import Any, Dict

DEFAULT_CONFIG: Dict[str, Any] = {
    "network": "mainnet",
    "rpc_url": "https://api.mainnet.network",
    "timeout": 30,
    "gas_limit": 21000,
    "max_retries": 3,
}


class ConfigLoader:
    def __init__(self, env_prefix: str = "FA_") -> None:
        self.env_prefix = env_prefix

    def load(self, overrides: Dict[str, Any] | None = None) -> Dict[str, Any]:
        config = DEFAULT_CONFIG.copy()
        
        for key in config:
            env_key = f"{self.env_prefix}{key.upper()}"
            if env_key in os.environ:
                val = os.environ[env_key]
                config[key] = self._cast_value(config[key], val)
                
        if overrides:
            config.update(overrides)
            
        return config

    @staticmethod
    def _cast_value(original: Any, value: str) -> Any:
        if isinstance(original, bool):
            return value.lower() in ("true", "1", "yes")
        if isinstance(original, int):
            return int(value)
        if isinstance(original, float):
            return float(value)
        return value


def load_config(overrides: Dict[str, Any] | None = None) -> Dict[str, Any]:
    loader = ConfigLoader()
    return loader.load(overrides)
