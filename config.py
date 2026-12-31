import os
import json
from typing import Any, Dict

class ConfigLoader:
    def __init__(self, defaults: Dict[str, Any], path: str = 'config.json'):
        self.path = path
        self.data = defaults
        self._load_and_merge()

    def _load_and_merge(self) -> None:
        try:
            if os.path.exists(self.path):
                with open(self.path, 'r') as f:
                    user_data = json.load(f)
                    self.data.update({k: v for k, v in user_data.items() if k in self.data})
        except (IOError, json.JSONDecodeError):
            pass

    def __getitem__(self, key: str) -> Any:
        return self.data[key]

    def __repr__(self) -> str:
        return f"Config(settings={list(self.data.keys())})"

DEFAULT_SETTINGS = {
    "api_key": "anonymous",
    "interval": 60,
    "symbols": ["BTC", "ETH"],
    "db_path": "tracker.db"
}

settings = ConfigLoader(DEFAULT_SETTINGS)