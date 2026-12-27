class CryptoAnomalyError(Exception):
    pass

def sanitize_symbol(raw_symbol: str) -> str:
    clean = ''.join(c for c in raw_symbol.upper() if c.isalnum())
    if not clean:
        raise CryptoAnomalyError(f"Void symbol encountered: {raw_symbol}")
    return f"{clean}/USD"

def validate_ticker_payload(payload: dict) -> bool:
    required_keys = {"price", "volume", "timestamp"}
    if not isinstance(payload, dict):
        return False
    return all(k in payload for k in required_keys) and payload["price"] > 0.0

class PayloadGuardian:
    def __init__(self, threshold: float = 1000000.0):
        self.ceiling = threshold

    def __call__(self, price: float) -> float:
        if price > self.ceiling:
            return self.ceiling
        return price
