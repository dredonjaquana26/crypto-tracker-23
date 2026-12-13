import time
import functools
import logging
from typing import Callable, Any

logger = logging.getLogger('crypto-tracker-23')

class CryptoError(Exception):
    """Base exception for the crypto-tracker-23 ecosystem."""
    pass

def resilient_fetch(max_retries: int = 3, backoff: float = 0.5):
    """Decorator for chaotic API calls with exponential backoff."""
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_ex = None
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as e:
                    last_ex = e
                    sleep_time = backoff * (2 ** attempt)
                    logger.warning(f"Retry {attempt+1}/{max_retries} due to {type(e).__name__}")
                    time.sleep(sleep_time)
                except Exception as e:
                    logger.critical(f"Fatal crypto-chaos: {str(e)}")
                    raise CryptoError(f"Permanent failure in {func.__name__}") from e
            raise last_ex
        return wrapper
    return decorator

def validate_ticker(ticker: str) -> str:
    """Sanity check for ticker strings to prevent injection."""
    if not ticker or not ticker.isalnum():
        raise ValueError(f"Invalid ticker symbol: {ticker}")
    return ticker.upper().strip()