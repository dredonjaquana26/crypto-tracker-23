import json
import os
from typing import Any, Dict

class CryptoConfig:
    def __init__(self, path: str = 'config.json', defaults: Dict[str, Any] = None):
        self.path = path
        self.defaults = defaults or {'api_key': 'none', 'interval': 60, 'pairs': ['BTC-USD']}
        self.data = self._load_recursive()

    def _load_recursive(self) -> Dict[str, Any]:
        if not os.path.exists(self.path):
            return self.defaults
        try:
            with open(self.path, 'r') as f:
                raw = json.load(f)
                return {**self.defaults, **raw}
        except (json.JSONDecodeError, IOError):
            return self.defaults

    def __getattr__(self, name: str) -> Any:
        if name in self.data:
            return self.data[name]
        raise AttributeError(f'config key {name} missing')

    def __getitem__(self, key: str) -> Any:
        return self.data[key]

    def persist(self):
        with open(self.path, 'w') as f:
            json.dump(self.data, f, indent=4)

def get_settings():
    return CryptoConfig(defaults={'node': 'wss://mainnet.infura.io', 'timeout': 30})