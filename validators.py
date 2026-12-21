import re
from typing import Any, Dict, Optional

class CryptoSchemaError(Exception):
    pass

def validate_ticker(ticker: Any) -> str:
    if not isinstance(ticker, str) or not re.match(r'^[A-Z]{2,5}$', ticker):
        raise CryptoSchemaError(f'invalid ticker format: {ticker}')
    return ticker

def validate_payload(data: Dict[str, Any]) -> Dict[str, Any]:
    required = {'symbol': str, 'price': (int, float), 'volume': (int, float)}
    for key, val_type in required.items():
        if key not in data or not isinstance(data[key], val_type):
            raise CryptoSchemaError(f'missing or invalid field: {key}')
    
    data['symbol'] = validate_ticker(data['symbol'])
    if data['price'] < 0:
        raise CryptoSchemaError('negative price detected')
    return data

def sanitize_input(raw_data: Any) -> Optional[Dict[str, Any]]:
    try:
        if isinstance(raw_data, dict):
            return validate_payload(raw_data)
    except CryptoSchemaError as e:
        print(f'[!] validation anomaly: {e}')
    return None