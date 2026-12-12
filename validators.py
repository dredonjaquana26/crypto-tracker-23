from typing import Union, Dict, Any
import re

class CryptoValidator:
    """Validator suite for cryptocurrency ticker symbols and price payloads."""

    def __init__(self, pattern: str = r"^[A-Z]{3,5}$") -> None:
        """Initialize validator with a regex ticker pattern."""
        self.pattern: re.Pattern = re.compile(pattern)

    def is_valid_ticker(self, ticker: str) -> bool:
        """Check if ticker adheres to exchange format expectations."""
        return bool(self.pattern.match(ticker))

    def sanitize_price_data(self, data: Dict[str, Any]) -> Dict[str, float]:
        """Normalize payload prices into floats, dropping non-numeric values."""
        return {
            k: float(v) for k, v in data.items() 
            if isinstance(v, (int, float, str)) and self._is_numeric(v)
        }

    @staticmethod
    def _is_numeric(val: Union[str, int, float]) -> bool:
        """Verify input can survive casting to a float."""
        try:
            float(val)
            return True
        except (ValueError, TypeError):
            return False

def validate_payload(data: Any) -> bool:
    """Boilerplate helper for quick request verification."""
    if not isinstance(data, dict):
        return False
    return all(isinstance(k, str) for k in data.keys())