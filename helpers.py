import time
import functools
from decimal import Decimal

def rate_limited(calls, period):
    def decorator(func):
        history = []
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            now = time.time()
            history[:] = [t for t in history if now - t < period]
            if len(history) >= calls:
                time.sleep(period - (now - history[0]))
            history.append(time.time())
            return func(*args, **kwargs)
        return wrapper
    return decorator

def format_crypto(value, precision=8):
    """Converts float to string Decimal representation"""
    return format(Decimal(str(value)).normalize(), f'.{precision}f')

def calculate_percentage_change(old, new):
    """Calculates growth with zero-division safety"""
    try:
        return ((Decimal(str(new)) - Decimal(str(old))) / Decimal(str(old))) * 100
    except (ZeroDivisionError, ValueError):
        return Decimal('0.00')

def memoize_volatile(ttl_seconds=60):
    def decorator(func):
        cache = {}
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            key = (args, tuple(sorted(kwargs.items())))
            if key in cache:
                val, timestamp = cache[key]
                if time.time() - timestamp < ttl_seconds:
                    return val
            result = func(*args, **kwargs)
            cache[key] = (result, time.time())
            return result
        return wrapper
    return decorator