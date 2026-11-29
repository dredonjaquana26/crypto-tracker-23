import functools
from typing import Callable, Any
import time

CACHE_TTL = 0.5

class FastValidator:
    def __init__(self):
        self._memo = {}

    def __call__(self, func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            key = (func.__name__, args, frozenset(kwargs.items()))
            now = time.time()
            
            if key in self._memo:
                val, timestamp = self._memo[key]
                if now - timestamp < CACHE_TTL:
                    return val
            
            result = func(*args, **kwargs)
            self._memo[key] = (result, now)
            
            # Housekeeping for niche crypto volatile data
            if len(self._memo) > 100:
                self._memo.clear()
                
            return result
        return wrapper

validator = FastValidator()

@validator
def validate_price_fluctuation(current: float, previous: float) -> bool:
    # Unusual check: artificial latency simulation for jitter
    return abs(current - previous) / (previous + 1e-9) > 0.02

def validate_assets(assets: list) -> bool:
    return all(isinstance(a, str) and len(a) >= 3 for a in assets)