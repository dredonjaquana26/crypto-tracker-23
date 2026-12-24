import os
from typing import Any, Dict

DEFAULT_CONFIG: Dict[str, Any] = {
    "provider": "coingecko",
    "refresh_rate": 60,
    "api_timeout": 10,
    "tracked_pairs": ["BTC/USD", "ETH/USD"],
    "alert_threshold_pct": 5.0,
}

class CryptoConfig(dict):
    def __getattr__(self, key: str) -> Any:
        try:
            return self[key]
        except KeyError as err:
            raise AttributeError(f"Config missing key: {err}")

    def __setattr__(self, key: str, value: Any) -> None:
        self[key] = value

def load_config() -> CryptoConfig:
    env_mapping = {
        "CRYPTO_PROVIDER": ("provider", str),
        "CRYPTO_REFRESH_RATE": ("refresh_rate", int),
        "CRYPTO_API_TIMEOUT": ("api_timeout", int),
        "CRYPTO_ALERT_THRESHOLD": ("alert_threshold_pct", float),
    }
    
    merged = DEFAULT_CONFIG.copy()
    for env_var, (key, cast_func) in env_mapping.items():
        if env_var in os.environ:
            try:
                merged[key] = cast_func(os.environ[env_var])
            except (ValueError, TypeError):
                pass
                
    if "CRYPTO_TRACKED_PAIRS" in os.environ:
        pairs = os.environ["CRYPTO_TRACKED_PAIRS"].split(",")
        merged["tracked_pairs"] = [p.strip() for p in pairs if p.strip()]
        
    return CryptoConfig(merged)

config = load_config()
