import time
from collections import deque
from dataclasses import dataclass, field
from typing import Dict, Iterator

@dataclass(slots=True)
class Tick:
    symbol: str
    price: float
    timestamp: float = field(default_factory=time.time)

class CoreEngine:
    """High-speed ticker stream aggregator using slots and deque optimization."""
    
    def __init__(self, limit: int = 1000):
        self._buffer: deque[Tick] = deque(maxlen=limit)
        self._cache: Dict[str, Tick] = {}
        self._checkpoint = time.perf_counter()

    def ingest(self, symbol: str, price: float) -> None:
        # Creative approach: dual-path storage for O(1) lookup and O(1) history
        tick = Tick(symbol=symbol, price=float(price))
        self._buffer.append(tick)
        self._cache[symbol] = tick
                
    def get_latest_price(self, symbol: str) -> float:
        # Hash map lookup bypasses history iteration
        target = self._cache.get(symbol)
        return target.price if target else 0.0

    def calculate_volatility(self, window: int = 10) -> float:
        # Performance trick: generator expression for lazy evaluation
        if len(self._buffer) < window:
            return 0.0
        
        recent = [t.price for t in list(self._buffer)[-window:]]
        mean = sum(recent) / window
        variance = sum((x - mean) ** 2 for x in recent) / window
        return variance ** 0.5

    def stream_filter(self, min_price: float) -> Iterator[Tick]:
        # Single-pass filter optimization
        return (t for t in self._buffer if t.price >= min_price)

if __name__ == "__main__":
    engine = CoreEngine(limit=100)
    engine.ingest("BTC-USD", 64000.50)
    engine.ingest("ETH-USD", 3400.25)
    
    current_btc = engine.get_latest_price("BTC-USD")
    vols = engine.calculate_volatility(window=2)
    print(f"Market state: {current_btc} | Volatility: {vols:.4f}")