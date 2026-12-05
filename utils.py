import time
import functools
from typing import Callable, Any

def rate_limited(max_calls: int, period: float) -> Callable:
    def decorator(func: Callable) -> Callable:
        last_called = [0.0]
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            elapsed = time.perf_counter() - last_called[0]
            left_to_wait = period - elapsed
            if left_to_wait > 0:
                time.sleep(left_to_wait)
            ret = func(*args, **kwargs)
            last_called[0] = time.perf_counter()
            return ret
        return wrapper
    return decorator

def sanitize_price(value: Any) -> float:
    try:
        return float(str(value).replace(',', ''))
    except (ValueError, TypeError):
        return 0.0

def format_crypto_pair(base: str, quote: str) -> str:
    return f"{base.upper()}/{quote.upper()}"

class DataPipeline:
    def __init__(self, processors: list):
        self.processors = processors

    def run(self, data: Any) -> Any:
        return functools.reduce(lambda d, p: p(d), self.processors, data)