import os
from typing import Any, Dict

DEFAULT_CONFIG: Dict[str, Any] = {
    "network": "mainnet",
    "rpc_timeout": 30,
    "gas_limit": 21000,
    "max_retries": 3,
    "slippage_tolerance": 0.005,
}


class ConfigLoader:
    def __init__(self, env_prefix: str = "FA_") -> None:
        self.env_prefix = env_prefix

    def load(self, overrides: Dict[str, Any] | None = None) -> Dict[str, Any]:
        config = DEFAULT_CONFIG.copy()
        for key in config:
            env_key = f"{self.env_prefix}{key.upper()}"
            if env_val := os.getenv(env_key):
                config[key] = self._cast_value(config[key], env_val)
        if overrides:
            config.update(overrides)
        return config

    @staticmethod
    def _cast_value(original: Any, value: str) -> Any:
        if isinstance(original, int):
            return int(value)
        if isinstance(original, float):
            return float(value)
        if isinstance(original, bool):
            return value.lower() in ("true", "1", "yes")
        return value


load_config = ConfigLoader().load
