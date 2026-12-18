from typing import Dict, Any, Union

class CryptoValidationError(ValueError):
    pass

def validate_ticker(ticker: Any) -> str:
    if not isinstance(ticker, str) or not ticker.isalnum():
        raise CryptoValidationError(f"Invalid ticker format: {ticker}")
    return ticker.upper()

def validate_price(price: Any) -> float:
    try:
        val = float(price)
    except (TypeError, ValueError):
        raise CryptoValidationError(f"Price must be numeric, got: {type(price).__name__}")
    if val < 0:
        raise CryptoValidationError(f"Price cannot be negative: {val}")
    return val

def sanitize_payload(payload: Dict[str, Any]) -> Dict[str, Union[str, float]]:
    required = {'ticker', 'price'}
    if not all(k in payload for k in required):
        missing = required - payload.keys()
        raise CryptoValidationError(f"Missing critical telemetry fields: {missing}")
    
    return {
        'ticker': validate_ticker(payload['ticker']),
        'price': validate_price(payload['price']),
        'volume': float(payload.get('volume', 0.0))
    }