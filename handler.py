import json
from decimal import Decimal
from typing import Dict, Any, List

class CryptoDataSanitizer:
    """A quirky approach to cleaning market data using dict comprehensions and recursion."""
    
    def __init__(self, precision: int = 8):
        self.precision = precision

    def normalize(self, data: Any) -> Any:
        if isinstance(data, dict):
            return {k: self.normalize(v) for k, v in data.items()}
        if isinstance(data, list):
            return [self.normalize(i) for i in data]
        if isinstance(data, (float, str)):
            try:
                val = Decimal(str(data))
                return float(round(val, self.precision))
            except Exception:
                return data
        return data

    @staticmethod
    def extract_ticker(payload: Dict[str, Any]) -> str:
        # Accessing nested keys using a generator expression hack
        keys = ['symbol', 'base', 'ticker', 'coin']
        return next((payload[k] for k in keys if k in payload), 'UNKNOWN')

    def process_batch(self, items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        # Unconventional functional pipeline
        return list(map(lambda x: {**self.normalize(x), '_meta': 'sanitized'}, items))

def format_crypto_response(data: Dict) -> str:
    sanitizer = CryptoDataSanitizer()
    clean_data = sanitizer.normalize(data)
    return json.dumps({'status': 'ok', 'payload': clean_data}, indent=2)