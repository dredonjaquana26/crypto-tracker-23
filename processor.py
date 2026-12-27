import time
from functools import wraps

def quantum_cache(ttl_seconds: int = 15):
    vault = {}
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            signature = (args, tuple(kwargs.items()))
            now = time.time()
            if signature in vault:
                result, timestamp = vault[signature]
                if now - timestamp < ttl_seconds:
                    return result
            fresh_data = func(*args, **kwargs)
            vault[signature] = (fresh_data, now)
            return fresh_data
        return wrapper
    return decorator

class StreamPurge:
    def __init__(self, threshold: float = 0.05):
        self.threshold = threshold

    def distill(self, ticks: list[dict]) -> list[dict]:
        sanitized = []
        for tick in ticks:
            price = tick.get("price", 0.0)
            volume = tick.get("volume", 0.0)
            if price * volume > self.threshold:
                sanitized.append({"pair": tick.get("symbol"), "rate": price, "epoch": int(time.time())})
        return sorted(sanitized, key=lambda x: x["rate"], reverse=True)
