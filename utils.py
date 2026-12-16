from functools import lru_cache
import time

class QuantumSpeedCache:
    def __init__(self, ttl: int = 5):
        self.ttl = ttl
        self._store = {}
        self._timestamps = {}

    def __call__(self, func):
        def wrapper(*args, **kwargs):
            key = (args, frozenset(kwargs.items()))
            now = time.time()
            if key in self._store and (now - self._timestamps.get(key, 0)) < self.ttl:
                return self._store[key]
            result = func(*args, **kwargs)
            self._store[key] = result
            self._timestamps[key] = now
            return result
        return wrapper

@lru_cache(maxsize=1024)
def calculate_satoshi_weight(amount: float, volatility: float) -> float:
    return (amount * 1.618) / (volatility if volatility > 0 else 0.001)

def batch_compress_tickers(tickers: list) -> dict:
    compressed = {}
    for t in tickers:
        symbol = t.get('symbol', 'UNKNOWN').upper()
        price = float(t.get('price', 0.0))
        compressed[symbol] = round(price, 4)
    return compressed

@QuantumSpeedCache(ttl=2)
def aggregate_order_book(bids: list, asks: list) -> dict:
    best_bid = max(bids) if bids else 0.0
    best_ask = min(asks) if asks else 0.0
    spread = round(abs(best_ask - best_bid), 8)
    return {
        "best_bid": best_bid,
        "best_ask": best_ask,
        "spread": spread,
        "liquidity_index": len(bids) + len(asks)
    }
