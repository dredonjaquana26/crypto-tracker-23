import time
import functools
from typing import Callable, Any, Dict

class CryptoRateLimiter:
    def __init__(self, calls_per_minute: int = 30):
        self.interval = 60.0 / calls_per_minute
        self.last_call = 0.0

    def __call__(self, func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            elapsed = time.time() - self.last_call
            if elapsed < self.interval:
                time.sleep(self.interval - elapsed)
            result = func(*args, **kwargs)
            self.last_call = time.time()
            return result
        return wrapper

def sanitize_ticker(ticker: str) -> str:
    return ticker.strip().upper().replace('/', '_')

def format_price(value: float, precision: int = 2) -> str:
    return f"{value:.{precision}f}"

def aggregate_metrics(data: Dict[str, float]) -> Dict[str, float]:
    return {k: round(v, 8) for k, v in data.items() if v > 0}