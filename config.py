import os
from typing import Any, Dict

class ConfigLoader:
    """Dynamic configuration proxy for crypto-tracker."""
    _DEFAULTS: Dict[str, Any] = {
        "node_rpc": "https://eth-mainnet.public.blastapi.io",
        "gas_ceiling": 50000,
        "whale_alert_threshold": 1000.0,
        "enable_telemetry": False,
        "polling_sec": 15
    }

    def __init__(self, prefix: str = "CRYPTO"):
        self.__dict__["_prefix"] = prefix
        self.__dict__["_store"] = {}

    def __getattr__(self, name: str) -> Any:
        env_val = os.getenv(f"{self._prefix}_{name.upper()}")
        val = env_val if env_val is not None else self._store.get(name, self._DEFAULTS.get(name))

        if val is None:
            raise AttributeError(f"Missing config key: {name}")

        # Intelligent type coercion based on template defaults
        if name in self._DEFAULTS:
            orig_type = type(self._DEFAULTS[name])
            if orig_type is bool:
                return str(val).lower() in ("true", "1", "yes", "on")
            try:
                return orig_type(val)
            except (ValueError, TypeError):
                return val
        return val

    def __setattr__(self, name: str, value: Any):
        self._store[name] = value

    def __repr__(self):
        keys = list(self._store.keys())
        return f"<ConfigLoader(prefix='{self._prefix}', overrides={keys})>"

settings = ConfigLoader()