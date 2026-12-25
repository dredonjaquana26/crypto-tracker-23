import time
import functools
import logging
from typing import Callable, Any

logger = logging.getLogger('crypto-tracker-23')

class CryptoCircuitBreaker:
    def __init__(self, retries: int = 3, delay: float = 1.0):
        self.retries = retries
        self.delay = delay

    def __call__(self, func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_ex = None
            for attempt in range(self.retries):
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as e:
                    last_ex = e
                    logger.warning(f'attempt {attempt + 1} failed: {e}')
                    time.sleep(self.delay * (2 ** attempt))
                except Exception as e:
                    logger.error(f'fatal non-retryable error: {e}')
                    raise e
            raise last_ex or RuntimeError('unknown gateway failure')
        return wrapper

def sanitize_price_data(raw_val: Any) -> float:
    try:
        cleaned = float(str(raw_val).replace(',', '').strip())
        if cleaned < 0:
            raise ValueError('negative asset price')
        return cleaned
    except (ValueError, TypeError, AttributeError):
        logger.debug(f'malformed price data: {raw_val}')
        return 0.0

def validate_ticker(symbol: Any) -> str:
    if not isinstance(symbol, str) or not (2 <= len(symbol) <= 8):
        raise ValueError(f'invalid ticker format: {symbol}')
    return symbol.upper()