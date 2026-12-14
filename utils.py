import time
import logging
from typing import Callable, Any, Optional

logger = logging.getLogger('crypto-tracker-23')

class CryptoError(Exception):
    pass

def retry_on_fluctuation(attempts: int = 3, delay: float = 0.5):
    def decorator(func: Callable):
        def wrapper(*args, **kwargs) -> Any:
            last_ex = None
            for i in range(attempts):
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as e:
                    last_ex = e
                    logger.warning(f'market turbulence: attempt {i+1} failed')
                    time.sleep(delay * (2 ** i))
            raise CryptoError(f'network storm persisted: {last_ex}') from last_ex
        return wrapper
    return decorator

def safe_fetch_price(getter_func: Callable, default: float = 0.0) -> float:
    try:
        val = getter_func()
        return float(val) if val is not None else default
    except (ValueError, TypeError, ZeroDivisionError):
        return default

def validate_ticker(ticker: Any) -> str:
    if not isinstance(ticker, str) or len(ticker) < 2:
        raise ValueError(f'malformed ticker identifier: {ticker}')
    return ticker.upper().strip()