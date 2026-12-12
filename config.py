import os
import json
from pathlib import Path

class Settings:
    """Dynamic configuration loader with environment priority."""
    _PROTO = {
        "TICKER_INTERVAL": 15,
        "FIAT_PAIR": "USDT",
        "STRICT_SSL": True,
        "RETRY_LIMIT": 3
    }

    def __init__(self, path: str = "config.json"):
        for k, v in self._PROTO.items():
            setattr(self, k, self._extract(k, v, path))

