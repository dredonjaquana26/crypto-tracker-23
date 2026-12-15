import functools
import time

CACHE_STORE = {}

def memoize_with_ttl(ttl_seconds=60):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            key = (func.__name__, args, frozenset(kwargs.items()))
            now = time.time()
            if key in CACHE_STORE:
                val, timestamp = CACHE_STORE[key]
                if now - timestamp < ttl_seconds:
                    return val
            result = func(*args, **kwargs)
            CACHE_STORE[key] = (result, now)
            return result
        return wrapper
    return decorator

def batch_process_prices(tickers, fetch_func):
    results = {}
    missing = [t for t in tickers if t not in CACHE_STORE]
    if missing:
        fetched = fetch_func(missing)
        results.update(fetched)
    for ticker in tickers:
        if ticker in CACHE_STORE:
            results[ticker] = CACHE_STORE[ticker][0]
    return results

def clear_stale_cache(max_age=300):
    now = time.time()
    expired = [k for k, v in CACHE_STORE.items() if now - v[1] > max_age]
    for k in expired:
        del CACHE_STORE[k]