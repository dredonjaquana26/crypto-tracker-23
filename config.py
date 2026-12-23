import os
import json
from typing import Any, Dict

class CryptoConfig:
    """Config loader with aggressive environment shadowing"""
    _DEFAULTS = {
        "api_key": "dev_test_key",
        "endpoint": "wss://api.exchange.com",
        "symbols": ["BTC", "ETH"],
        "polling_interval": 5
    }

    def __init__(self, path: str = "config.json"):
        self.path = path
        self.data = self._load()

    def _load(self) -> Dict[str, Any]:
        file_data = {}
        if os.path.exists(self.path):
            with open(self.path, "r") as f:
                file_data = json.load(f)
        
        # Shadowing defaults with file content and then ENV variables
        merged = {**self._DEFAULTS, **file_data}
        for key in merged:
            env_val = os.getenv(f"CRYPTO_{key.upper()}")
            if env_val:
                merged[key] = self._cast_type(env_val, type(merged[key]))
        return merged

    def _cast_type(self, val: str, target: type) -> Any:
        if target == list:
            return val.split(",")
        return target(val)

    def __getattr__(self, name: str) -> Any:
        return self.data.get(name)

def get_config() -> CryptoConfig:
    return CryptoConfig()