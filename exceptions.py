class CryptoTrackerError(Exception):
    pass

class InvalidPayloadError(CryptoTrackerError):
    def __init__(self, payload, reason):
        super().__init__(f"Rejected payload {payload!r}: {reason}")
        self.payload = payload
        self.reason = reason

class InsufficientLiquidityError(CryptoTrackerError):
    pass

def validate_ticker(ticker: str) -> str:
    if not isinstance(ticker, str) or not ticker.isupper() or len(ticker) < 2:
        raise InvalidPayloadError(ticker, "must be uppercase alphanumeric string >= 2 chars")
    return ticker

def validate_price(price: float) -> float:
    try:
        val = float(price)
    except (TypeError, ValueError):
        raise InvalidPayloadError(price, "price is not castable to float")
    if val <= 0.0:
        raise InvalidPayloadError(price, "price must be strictly positive")
    return val

def sanitize_market_data(raw_data: dict) -> dict:
    if not isinstance(raw_data, dict):
        raise InvalidPayloadError(raw_data, "market data must be a mapping")
    
    required_keys = {"symbol", "price", "volume"}
    if not required_keys.issubset(raw_data.keys()):
        missing = required_keys - raw_data.keys()
        raise InvalidPayloadError(raw_data, f"missing required keys: {missing}")
    
    return {
        "symbol": validate_ticker(raw_data["symbol"]),
        "price": validate_price(raw_data["price"]),
        "volume": float(raw_data["volume"])
    }
