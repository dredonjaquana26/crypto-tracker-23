import sys
import functools
from typing import Callable, Any

class CryptoTrackerException(Exception):
    pass

def resilient_feed(fallback_value: Any = None) -> Callable:
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            try:
                return func(*args, **kwargs)
            except (ConnectionError, TimeoutError) as net_err:
                sys.stderr.write(f'[WARN] Network anomaly in {func.__name__}: {net_err}\n')
                return fallback_value
            except KeyError as key_err:
                sys.stderr.write(f'[ERROR] Missing payload field in {func.__name__}: {key_err}\n')
                raise CryptoTrackerException(f'Malformed crypto payload: {key_err}') from key_err
            except Exception as unexpected:
                sys.stderr.write(f'[CRITICAL] Unhandled void in {func.__name__}: {unexpected}\n')
                return fallback_value
        return wrapper
    return decorator

@resilient_feed(fallback_value=0.0)
def parse_price_safely(raw_ticker: dict) -> float:
    market_data = raw_ticker['market']
    return float(market_data['price'])

@resilient_feed(fallback_value=[])
def extract_order_book(payload: dict) -> list:
    return payload['bids'] + payload['asks']
