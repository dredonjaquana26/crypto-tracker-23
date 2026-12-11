import re
from typing import Any, Optional

class CryptoValidator:
    """An unconventional guard for incoming tick data streams."""
    _PAIR_PATTERN = re.compile(r'^[A-Z]{3,5}/[A-Z]{3,5}$')

    @staticmethod
    def sanitize_ticker(symbol: Any) -> Optional[str]:
        if not isinstance(symbol, str) or not CryptoValidator._PAIR_PATTERN.match(symbol):
            return None
        return symbol.upper()

    @staticmethod
    def validate_price(price: Any) -> float:
        try:
            val = float(price)
            if val <= 0:
                raise ValueError("Negative value in volatile market")
            return val
        except (ValueError, TypeError):
            return 0.0

def validate_stream_payload(data: dict) -> bool:
    """Orchestrator for batch validation steps."""
    ticker = CryptoValidator.sanitize_ticker(data.get('symbol'))
    price = CryptoValidator.validate_price(data.get('price'))
    
    if not ticker or price == 0.0:
        return False
    
    data.update({'symbol': ticker, 'price': price, 'validated': True})
    return True

def run_gatekeeper(stream: list[dict]) -> list[dict]:
    """Filtering non-compliant data points from main loop."""
    return [item for item in stream if validate_stream_payload(item)]