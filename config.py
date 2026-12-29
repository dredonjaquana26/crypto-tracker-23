import os
from typing import Any, Dict

class CryptoConfig(dict):
    def __init__(self, defaults: Dict[str, Any]):
        super().__init__(defaults)
        self._load_from_env()

    def _load_from_env(self) -> None:
        prefix = "CRYPTO_"
        for key in self.keys():
            env_key = f"{prefix}{key.upper()}"
            if env_key in os.environ:
                val = os.environ[env_key]
                self[key] = self._cast(val, type(self[key]))

    def _cast(self, val: str, target_type: type) -> Any:
        if target_type is bool:
            return val.lower() in ("true", "1", "yes", "on")
        try:
            return target_type(val)
        except (ValueError, TypeError):
            return val

    def __getattr__(self, item: str) -> Any:
        if item in self:
            return self[item]
        raise AttributeError(f"Config key not found: {item}")

DEFAULT_CONFIG = {
    "api_endpoint": "https://api.coingecko.com/api/v3",
    "timeout_seconds": 10,
    "rate_limit_delay": 1.5,
    "debug_mode": False,
    "tracked_assets": ["bitcoin", "ethereum", "solana"]
}

settings = CryptoConfig(DEFAULT_CONFIG)