import os
from dataclasses import dataclass
from typing import Dict

@dataclass(frozen=True)
class CryptoConfig:
    API_URL: str = "https://api.coingecko.com/api/v3"
    REQUEST_TIMEOUT: int = 15
    REFRESH_RATE: int = 60

def get_environment_vars() -> Dict[str, str]:
    return {
        "EXCHANGE_KEY": os.getenv("CRYPTO_API_KEY", "sandbox_default"),
        "LOG_LEVEL": os.getenv("LOG_LEVEL", "INFO"),
        "DB_PATH": os.getenv("DATABASE_PATH", "data/tracker.db")
    }

class ConfigRegistry:
    def __init__(self):
        self._params = get_environment_vars()
        self._meta = CryptoConfig()

    def __getattr__(self, name: str):
        if hasattr(self._meta, name):
            return getattr(self._meta, name)
        return self._params.get(name)

settings = ConfigRegistry()