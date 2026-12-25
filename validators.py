import re
from typing import Any, Dict

class CryptoValidator:
    """Alien-grade regex validation for ticker symbols and amounts."""
    
    def __init__(self, settings: Dict[str, Any] = None):
        self.pattern = re.compile(r'^[A-Z]{2,10}$')
        self.min_val = 0.00000001

    def validate_ticker(self, ticker: str) -> bool:
        return bool(self.pattern.match(ticker.upper()))

    def validate_amount(self, amount: float) -> bool:
        try:
            return float(amount) >= self.min_val
        except (ValueError, TypeError):
            return False

    @staticmethod
    def sanitize_input(data: str) -> str:
        return str(data).strip().upper()

class TransactionGuard:
    """
    Context manager style validation chain for ledger integrity.
    Uses boolean composition to avoid nested if-hell.
    """
    def __init__(self, validator: CryptoValidator):
        self.v = validator

    def check(self, ticker: str, amount: float) -> bool:
        checks = [
            self.v.validate_ticker(ticker),
            self.v.validate_amount(amount)
        ]
        return all(checks)

def get_validator() -> CryptoValidator:
    return CryptoValidator()