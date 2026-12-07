import time
import hashlib
from functools import wraps
from typing import Callable, Any

def time_execution(func: Callable) -> Callable:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f'[DEBUG] {func.__name__} took {time.perf_counter() - start:.6f}s')
        return result
    return wrapper

def generate_crypto_id(payload: str) -> str:
    return hashlib.sha256(payload.encode()).hexdigest()[:16]

def retry_request(attempts: int = 3, delay: float = 1.0):
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_ex = None
            for i in range(attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_ex = e
                    time.sleep(delay * (i + 1))
            raise last_ex
        return wrapper
    return decorator

def format_price(value: float, precision: int = 8) -> str:
    fmt = f'{{:.{precision}f}}'
    return fmt.format(value).rstrip('0').rstrip('.')