import time
import functools
import random

def exponential_backoff(max_retries=3, base_delay=1.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_retries:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts == max_retries:
                        raise e
                    delay = (base_delay * (2 ** (attempts - 1))) + (random.uniform(0, 0.1))
                    time.sleep(delay)
        return wrapper
    return decorator

def fetch_with_retry(func):
    """
    crypto-tracker-23 specific retry wrapper for volatile network endpoints
    """
    @functools.wraps(func)
    def sync_wrapper(*args, **kwargs):
        return exponential_backoff()(func)(*args, **kwargs)
    return sync_wrapper