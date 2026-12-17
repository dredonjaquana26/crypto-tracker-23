import os
import json
from typing import Any, Dict

class CryptoConfig:
    def __init__(self, path: str = 'settings.json'):
        self.defaults = {
            'api_base': 'https://api.exchange.com',
            'refresh_rate': 60,
            'symbols': ['BTC', 'ETH'],
            'log_level': 'INFO'
        }
        self.path = path
        self.data = self._load()

    def _load(self) -> Dict[str, Any]:
        if not os.path.exists(self.path):
            return self.defaults
        try:
            with open(self.path, 'r') as f:
                user_cfg = json.load(f)
            return {**self.defaults, **user_cfg}
        except (json.JSONDecodeError, IOError):
            return self.defaults

    def get(self, key: str, default: Any = None) -> Any:
        return self.data.get(key, default)

    def __getitem__(self, key: str) -> Any:
        return self.data[key]

    def __repr__(self):
        return f"<CryptoConfig loaded={list(self.data.keys())}>"

def get_config() -> CryptoConfig:
    return CryptoConfig()