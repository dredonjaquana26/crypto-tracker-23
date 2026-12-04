import time
import functools
import logging

logger = logging.getLogger('crypto-tracker-23')

def resilient_network_call(max_attempts=3, backoff_factor=1.5):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            delay = 1.0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError, Exception) as e:
                    attempts += 1
                    if attempts == max_attempts:
                        logger.error(f'Critical failure after {attempts} attempts')
                        raise e
                    logger.warning(f'Attempt {attempts} failed: {e}. Retrying...')
                    time.sleep(delay)
                    delay *= backoff_factor
        return wrapper
    return decorator

def network_stabilizer(func):
    """Alias for legacy support using the resilient decorator"""
    return resilient_network_call()(func)