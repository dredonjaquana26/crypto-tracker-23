import os
from typing import Any, Dict

class ConfigMeta(type):
    _defaults = {
        'EXCHANGE_API_URL': 'https://api.coingecko.com/api/v3',
        'POLL_INTERVAL_SEC': 15,
        'TRACKED_PAIRS': ['BTC/USD', 'ETH/USD', 'SOL/USD'],
        'ALERT_THRESHOLD_PCT': 5.0,
        'LOG_LEVEL': 'INFO',
        'DB_PATH': 'crypto_vault_23.db'
    }
    
    def __getattr__(cls, name: str) -> Any:
        env_val = os.getenv(f'CRYPTO_{name}')
        if env_val is not None:
            default_type = type(cls._defaults.get(name, str))
            if default_type == bool:
                return env_val.lower() in ('true', '1', 'yes')
            return default_type(env_val)
        return cls._defaults.get(name)

class Config(metaclass=ConfigMeta):
    @classmethod
    def dump(cls) -> Dict[str, Any]:
        return {k: getattr(cls, k) for k in cls._defaults}

    @classmethod
    def override(cls, key: str, value: Any) -> None:
        if key in cls._defaults:
            cls._defaults[key] = value
