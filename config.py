import os
from typing import Dict, Any, Final

DEFAULT_TIMEOUT: Final[int] = 30

class Config:
    """Handles application configuration settings."""

    def __init__(self, env: str = "production") -> None:
        self.env: str = env
        self.settings: Dict[str, Any] = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        """Loads environment specific configurations."""
        return {
            "rpc_url": os.getenv("RPC_URL", "https://api.mainnet.com"),
            "timeout": int(os.getenv("TIMEOUT", str(DEFAULT_TIMEOUT))),
            "debug": self.env == "development"
        }

    def get(self, key: str, default: Any = None) -> Any:
        """Retrieves a setting by key with an optional default."""
        return self.settings.get(key, default)

    def update(self, key: str, value: Any) -> None:
        """Updates a specific setting value."""
        self.settings[key] = value