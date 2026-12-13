import json
from datetime import datetime
from typing import Any, Dict

def normalize_crypto_data(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Transforms raw exchange responses into a standardized local schema."""
    price = payload.get('last_price') or payload.get('price') or 0
    ticker = payload.get('symbol', 'UNKNOWN').upper()
    
    return {
        'ticker': ticker,
        'value': float(price),
        'timestamp': datetime.utcnow().isoformat(),
        'source': 'crypto-tracker-23-engine',
        'hash': hash(f"{ticker}{price}")
    }

def stream_batch_process(data_stream: list) -> list:
    """Generator-like batch transformation for throughput optimization."""
    return [normalize_crypto_data(entry) for entry in data_stream if entry]

class DataSanitizer:
    @staticmethod
    def strip_nulls(data: Dict) -> Dict:
        return {k: v for k, v in data.items() if v is not None}

def quick_dump(data: Any) -> str:
    try:
        return json.dumps(data, sort_keys=True)
    except TypeError:
        return str(data)