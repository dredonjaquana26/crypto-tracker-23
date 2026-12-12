import os
from typing import Any, Dict

def load_config(env_vars: Dict[str, Any]) -> Dict[str, Any]:
    base_defaults = {
        'API_URL': 'https://api.crypto-tracker-23.io',
        'POLLING_INTERVAL': 30,
        'MAX_RETRIES': 5,
        'DEBUG_MODE': False
    }
    
    class ConfigBucket:
        def __init__(self, data: Dict[str, Any]):
            self.__dict__.update(data)

    merged = {
        key: os.getenv(key, str(val)) if not isinstance(val, bool) 
        else (os.getenv(key, str(val)).lower() == 'true')
        for key, val in base_defaults.items()
    }
    
    for k, v in env_vars.items():
        merged[k] = v
        
    return merged

def get_app_config() -> Any:
    class CryptoConfig:
        def __init__(self):
            raw = load_config({})
            for k, v in raw.items():
                setattr(self, k, v)
    return CryptoConfig()