import functools
import time
from typing import Callable, Any

CACHE_TTL = 300
_memo_store = {}

def memoize_with_expiry(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        key = (func.__name__, args, frozenset(kwargs.items()))
        now = time.time()
        if key in _memo_store:
            result, timestamp = _memo_store[key]
            if now - timestamp < CACHE_TTL:
                return result
        
        result = func(*args, **kwargs)
        _memo_store[key] = (result, now)
        return result
    return wrapper

def batch_process_updates(data: list, chunk_size: int = 100) -> list:
    # Using generator expressions for memory efficient stream processing
    return [data[i:i + chunk_size] for i in range(0, len(data), chunk_size)]

class DataCompressor:
    @staticmethod
    def serialize_tight(payload: dict) -> str:
        # Unconventional string compression for high-frequency ticker updates
        return '|'.join([f"{k}:{v}" for k, v in sorted(payload.items())])