import os
from typing import Any, Dict

def load_config(overrides: Dict[str, Any] = None) -> Dict[str, Any]:
    defaults = {
        "api_key": "dev_test_key_001",
        "base_url": "https://api.exchange.com",
        "refresh_rate": 30,
        "tracked_pairs": ["BTC/USDT", "ETH/USDT"]
    }
    
    env_mapping = {
        "API_KEY": "api_key",
        "BASE_URL": "base_url",
        "REFRESH": "refresh_rate"
    }

    config = defaults.copy()
    
    for env_key, config_key in env_mapping.items():
        if env_val := os.getenv(env_key):
            config[config_key] = env_val
            
    if overrides:
        config.update(overrides)
        
    return config

class ConfigProxy:
    def __init__(self, cfg):
        self._cfg = cfg
    def __getattr__(self, name):
        return self._cfg.get(name)

app_config = ConfigProxy(load_config())