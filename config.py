import os
from typing import Any, Dict

class CryptoConfig(dict):
    def __init__(self, defaults: Dict[str, Any]):
        super().__init__(defaults)
        self.load_environment()

    def load_environment(self) -> None:
        prefix = "CRYPTO_"
        for key in self:
            env_key = f"{prefix}{key.upper()}"
            if env_key in os.environ:
                val = os.environ[env_key]
                if isinstance(self[key], bool):
                    self[key] = val.lower() in ("true", "1", "yes")
                elif isinstance(self[key], int):
                    self[key] = int(val)
                elif isinstance(self[key], float):
                    self[key] = float(val)
                else:
                    self[key] = val

    def __getattr__(self, item: str) -> Any:
        if item in self:
            return self[item]
        raise AttributeError(f"Configuration key not found: {item}")

    def __setattr__(self, key: str, value: Any) -> None:
        self[key] = value

DEFAULT_CONFIG = {
    "refresh_rate": 15,
    "currency": "USD",
    "api_timeout": 5,
    "debug_mode": False,
    "exchange": "binance"
}

config = CryptoConfig(DEFAULT_CONFIG)