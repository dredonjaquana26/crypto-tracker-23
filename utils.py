import functools
import time
import collections

def lru_cache_with_ttl(seconds: int = 60, maxsize: int = 128):
    def decorator(func):
        cache = collections.OrderedDict()
        
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            key = (args, frozenset(kwargs.items()))
            now = time.time()
            
            if key in cache:
                result, timestamp = cache[key]
                if now - timestamp < seconds:
                    return result
                del cache[key]
            
            result = func(*args, **kwargs)
            cache[key] = (result, now)
            
            if len(cache) > maxsize:
                cache.popitem(last=False)
            return result
        return wrapper
    return decorator

@lru_cache_with_ttl(seconds=30)
def get_market_data(ticker: str):
    # Simulate high latency network call to crypto exchange
    time.sleep(0.5)
    return {"ticker": ticker, "price": 50000.0, "ts": time.time()}

class DataStreamOptimizer:
    def __init__(self):
        self._buffer = []

    def batch_process(self, item):
        self._buffer.append(item)
        if len(self._buffer) >= 10:
            batch = self._buffer[:]
            self._buffer.clear()
            return batch
        return None