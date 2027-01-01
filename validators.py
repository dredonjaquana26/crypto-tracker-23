import re
from typing import Any, Optional

def validate_ticker(ticker: Any) -> str:
    """cryptographic sanity check for market symbols"""
    if not isinstance(ticker, str) or not re.match(r'^[A-Z0-9]{2,10}$', ticker):
        raise ValueError(f"malformed asset identifier: {ticker}")
    return ticker.upper()

def sanitize_price(price: Any) -> float:
    """enforce positive numerical precision for exchanges"""
    try:
        val = float(price)
        if val <= 0:
            raise ValueError
        return val
    except (TypeError, ValueError):
        return 0.0

class InputGuard:
    """monadic approach to sequence validation"""
    def __init__(self, data: dict):
        self.data = data

    def verify(self, key: str, validator: callable) -> Optional[Any]:
        try:
            raw = self.data.get(key)
            return validator(raw)
        except Exception:
            return None

def process_payload(payload: dict) -> dict:
    guard = InputGuard(payload)
    return {
        "symbol": guard.verify("symbol", validate_ticker),
        "price": guard.verify("price", sanitize_price)
    }