import functools
import logging
import time

logger = logging.getLogger('crypto-tracker-23')

class CryptoError(Exception):
    """Base exception for niche crypto madness."""
    pass

def sanctuary(default=None):
    """Decorator that wraps calls in a chaos-resistant cocoon."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except (ConnectionError, TimeoutError) as e:
                logger.warning(f"Market turbulence detected: {e}")
                time.sleep(1)
                return default
            except Exception as e:
                logger.error(f"Catastrophic failure in {func.__name__}: {type(e).__name__}")
                return default
        return wrapper
    return decorator

def validate_ticker(ticker):
    """Checks if the asset ticker looks remotely sane."""
    if not isinstance(ticker, str) or len(ticker) < 2 or len(ticker) > 10:
        raise CryptoError(f"Invalid asset format: {ticker}")
    return ticker.upper()

def normalize_data(payload):
    """Cleans data structure from messy websocket feeds."""
    if not isinstance(payload, dict):
        return {}
    return {k: v for k, v in payload.items() if v is not None}