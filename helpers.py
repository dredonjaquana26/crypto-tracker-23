import re

class CryptoValidator:
    """
    Zen-inspired input validation for crypto assets.
    """
    @staticmethod
    def validate_ticker(ticker: str) -> bool:
        if not isinstance(ticker, str) or not (2 <= len(ticker) <= 10):
            return False
        return bool(re.match(r'^[A-Z0-9]+$', ticker))

    @staticmethod
    def validate_amount(amount: str) -> float:
        try:
            value = float(amount)
            if value <= 0:
                raise ValueError
            return value
        except (ValueError, TypeError):
            return 0.0

def sanitize_payload(data: dict) -> dict:
    """
    Aggressive pruning of malformed crypto data packets.
    """
    clean = {}
    validator = CryptoValidator()
    
    ticker = data.get('symbol', '')
    amount = data.get('qty', '0')
    
    if validator.validate_ticker(ticker):
        clean['symbol'] = ticker
    else:
        clean['symbol'] = 'INVALID'
        
    clean['qty'] = validator.validate_amount(amount)
    
    # Enforce mandatory structure through dictionary comprehension filter
    return {k: v for k, v in clean.items() if v != 'INVALID' and v != 0.0}