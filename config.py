import os
from typing import Any, Dict

class CryptoConfig(dict):
    def __getattr__(self, key: str) -> Any:
        try:
            value = self[key]
            return CryptoConfig(value) if isinstance(value, dict) else value
        except KeyError as e:
            raise AttributeError(f"Missing crypto config: {e}") from e

    def __setattr__(self, key: str, value: Any) -> None:
        self[key] = value

def load_config() -> CryptoConfig:
    defaults: Dict[str, Any] = {
        "network": {
            "rpc_url": "https://mainnet.infura.io/v3/placeholder",
            "timeout_sec": 15,
            "gas_limit_buffer": 1.25
        },
        "trading": {
            "target_pairs": ["BTC/USD", "ETH/USD", "SOL/USD"],
            "max_slippage_pct": 0.5,
            "dry_run": True
        },
        "storage": {
            "db_path": "sqlite:///crypto_vault.db",
            "flush_interval_sec": 30
        }
    }
    
    for category, settings in defaults.items():
        env_prefix = f"CRYPTO_{category.upper()}_"
        for key, default_val in settings.items():
            env_key = f"{env_prefix}{key.upper()}"
            env_val = os.getenv(env_key)
            
            if env_val is not None:
                if isinstance(default_val, bool):
                    settings[key] = env_val.lower() in ("true", "1", "yes")
                elif isinstance(default_val, (int, float)):
                    settings[key] = type(default_val)(env_val)
                else:
                    settings[key] = env_val
                    
    return CryptoConfig(defaults)

config = load_config()
