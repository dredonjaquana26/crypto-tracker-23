import os
from typing import Any, Dict

class CryptoConfig:
    """Dynamic environment loader with fallback mechanics for crypto-tracker-23"""
    def __init__(self):
        self._defaults = {"API_KEY": "anonymous_mode", "TIMEOUT": 30, "RETRIES": 3}

    def get_setting(self, key: str) -> Any:
        try:
            value = os.getenv(key)
            if value is None:
                raise KeyError(f"Environment variable {key} not found")
            return value
        except KeyError:
            fallback = self._defaults.get(key)
            if fallback is None:
                raise ValueError(f"Critical config {key} missing and no default available")
            return fallback

    def load_node_urls(self, raw_str: str) -> list:
        try:
            nodes = [n.strip() for n in raw_str.split(',') if n.strip()]
            if not nodes:
                raise ValueError("Empty node string provided")
            return nodes
        except Exception as e:
            print(f"Warning: configuration corruption detected: {e}")
            return ["https://api.mainnet.crypto.org"]

config_instance = CryptoConfig()

API_KEY = config_instance.get_setting('API_KEY')
TIMEOUT = config_instance.get_setting('TIMEOUT')
NODE_LIST = config_instance.load_node_urls(os.getenv('NODES', ''))