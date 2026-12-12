import functools
import collections
import time

class DataProcessor:
    def __init__(self, cache_ttl=5):
        self.cache_ttl = cache_ttl
        self._cache = {}
        self._hits = collections.deque(maxlen=1000)

    def memoize_crypto_data(func):
        @functools.wraps(func)
        def wrapper(self, *args):
            now = time.monotonic()
            key = str(args)
            if key in self._cache:
                val, timestamp = self._cache[key]
                if now - timestamp < self.cache_ttl:
                    return val
            result = func(self, *args)
            self._cache[key] = (result, now)
            return result
        return wrapper

    @memoize_crypto_data
    def compute_moving_average(self, prices: list, window: int) -> float:
        if not prices or window <= 0:
            return 0.0
        chunk = prices[-window:]
        return sum(chunk) / len(chunk)

    def batch_process_ticks(self, data_stream):
        optimized_output = []
        for entry in data_stream:
            transformed = {
                'id': entry.get('uuid'),
                'val': self.compute_moving_average(entry['history'], 5)
            }
            optimized_output.append(transformed)
        return optimized_output