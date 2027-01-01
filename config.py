import os
from typing import Any, Dict

DEFAULT_CONFIG: Dict[str, Any] = {
    "RPC_ENDPOINT": "https://api.mainnet-beta.solana.com",
    "WALLET_ADDRESS": "",
    "SLIPPAGE_TOLERANCE": 0.005,
    "MAX_RETRIES": 3,
    "LOG_LEVEL": "INFO"
}

def load_config() -> Dict[str, Any]:
    config = DEFAULT_CONFIG.copy()
    env_vars = {
        "RPC_ENDPOINT": os.getenv("FRAGRANTAUTO_RPC"),
        "WALLET_ADDRESS": os.getenv("FRAGRANTAUTO_WALLET"),
        "SLIPPAGE_TOLERANCE": os.getenv("FRAGRANTAUTO_SLIPPAGE"),
        "MAX_RETRIES": os.getenv("FRAGRANTAUTO_RETRIES"),
        "LOG_LEVEL": os.getenv("FRAGRANTAUTO_LOG_LEVEL")
    }
    
    for key, value in env_vars.items():
        if value is not None:
            if isinstance(config[key], float):
                config[key] = float(value)
            elif isinstance(config[key], int):
                config[key] = int(value)
            else:
                config[key] = value
    return config

config = load_config()