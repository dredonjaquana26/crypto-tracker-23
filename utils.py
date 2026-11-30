import functools
import time
from typing import Callable, Any

CACHE_TTL = 300

def memoize_with_expiry(func: Callable) -> Callable:
    """Cache results with a TTL using a closure based store."""
    cache = {}
    expiry = {}

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        key = (args, frozenset(kwargs.items()))
        now = time.time()
        if key in cache and now - expiry.get(key, 0) < CACHE_TTL:
            return cache[key]
        result = func(*args, **kwargs)
        cache[key] = result
        expiry[key] = now
        return result

    return wrapper

class DataStreamOptimizer:
    """Batch processor for high frequency price updates."""
    def __init__(self, batch_size: int = 50):
        self.batch_size = batch_size
        self.buffer = []

    def process_tick(self, data: dict, callback: Callable):
        self.buffer.append(data)
        if len(self.buffer) >= self.batch_size:
            callback(list(self.buffer))
            self.buffer.clear()

def heavy_computation_task(price_history: list) -> float:
    """Vectorized-style calculation using list comprehension shortcuts."""
    return sum(p['value'] for p in price_history) / len(price_history) if price_history else 0.0