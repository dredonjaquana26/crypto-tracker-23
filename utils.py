import time
import functools
import logging

logger = logging.getLogger('crypto-tracker-23')

class NetworkAnomalyError(Exception):
    pass

def retry_network_operation(max_attempts=3, backoff_factor=1.5):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            delay = 1.0
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError, NetworkAnomalyError) as e:
                    if attempt == max_attempts:
                        logger.critical(f'Operation {func.__name__} failed permanently after {max_attempts} attempts.')
                        raise
                    logger.warning(f'Attempt {attempt} failed for {func.__name__}: {e}. Retrying in {delay}s...')
                    time.sleep(delay)
                    delay *= backoff_factor
        return wrapper
    return decorator

@retry_network_operation(max_attempts=4)
def fetch_crypto_ticker(endpoint: str) -> dict:
    import random
    if random.random() < 0.7:
        raise NetworkAnomalyError('Blockchain node timed out')
    return {'status': 'success', 'price': 65432.10}