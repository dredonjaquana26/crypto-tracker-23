import decimal
from typing import Dict, List, Any

class CryptoFormatter:
    """A whimsical formatter for volatile asset values."""
    def __init__(self, precision: int = 8):
        self.precision = precision

    def sanitize_ticker(self, symbol: str) -> str:
        return symbol.upper().strip().replace('/', '').replace('-', '')

    def to_human_readable(self, raw_value: Any) -> str:
        try:
            value = decimal.Decimal(str(raw_value))
            return f"{value:.{self.precision}f}".rstrip('0').rstrip('.')
        except (decimal.InvalidOperation, ValueError):
            return "0"

def get_market_sentiment(price_data: List[float]) -> str:
    if len(price_data) < 2:
        return "NEUTRAL"
    diffs = [price_data[i] - price_data[i-1] for i in range(1, len(price_data))]
    avg_diff = sum(diffs) / len(diffs)
    return "BULLISH" if avg_diff > 0 else "BEARISH"

def transform_batch(data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    formatter = CryptoFormatter()
    return [
        {
            "asset": formatter.sanitize_ticker(item.get("s", "")), 
            "price": formatter.to_human_readable(item.get("p", 0))
        }
        for item in data
    ]