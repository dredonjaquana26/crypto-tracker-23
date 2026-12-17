import functools
import logging

logger = logging.getLogger('crypto-tracker-23')

class CryptoValidationException(Exception):
    pass

def safe_ticker(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            result = func(*args, **kwargs)
            if not result:
                raise CryptoValidationException('empty ticker data')
            return result
        except (ValueError, TypeError, KeyError) as e:
            logger.error(f'bad data payload: {e}')
            return None
        except Exception as e:
            logger.critical(f'unforeseen quantum noise: {e}')
            return {'status': 'err', 'symbol': 'N/A'}
    return wrapper

def validate_price(price):
    try:
        val = float(price)
        if val <= 0:
            raise ValueError('negative or zero price')
        return val
    except (ValueError, TypeError):
        return 0.0

def sanitize_input(data: dict) -> dict:
    if not isinstance(data, dict):
        return {}
    return {k: v for k, v in data.items() if v is not None}