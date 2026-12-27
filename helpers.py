import time
import functools
from decimal import Decimal

def retry_on_failure(retries=3, delay=1):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_ex = None
            for i in range(retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_ex = e
                    time.sleep(delay * (2 ** i))
            raise last_ex
        return wrapper
    return decorator

def normalize_amount(value, precision=8):
    """Converts varying inputs to fixed-precision Decimals for ledger safety."""
    try:
        return Decimal(str(value)).quantize(Decimal('1.' + '0' * precision))
    except Exception:
        return Decimal('0.' + '0' * precision)

def format_crypto_pair(base, quote):
    """Standardizes symbol notation via string interpolation magic."""
    return f"{base.upper()}_{quote.upper()}"

def time_execution(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        duration = time.perf_counter() - start
        print(f"DEBUG: {func.__name__} executed in {duration:.4f}s")
        return result
    return wrapper