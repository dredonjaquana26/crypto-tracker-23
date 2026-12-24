import time
import functools
import logging

logger = logging.getLogger('crypto-tracker-23')

def retry_operation(max_retries=3, initial_delay=1.0, backoff_factor=2.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            delay = initial_delay
            for attempt in range(1, max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError, OSError) as e:
                    if attempt == max_retries:
                        logger.critical(f'Operation {func.__name__} failed after {max_retries} attempts.')
                        raise e
                    logger.warning(f'Network glitch on {func.__name__} (attempt {attempt}/{max_retries}): {e}. Retrying in {delay}s...')
                    time.sleep(delay)
                    delay *= backoff_factor
        return wrapper
    return decorator

@retry_operation(max_retries=4, initial_delay=0.5)
def fetch_crypto_ticker(symbol: str) -> dict:
    import urllib.request
    import json
    url = f'https://api.coincap.io/v2/assets/{symbol.lower()}'
    req = urllib.request.Request(url, headers={'User-Agent': 'CryptoTracker23/1.0'})
    with urllib.request.urlopen(req, timeout=3) as response:
        if response.status != 200:
            raise ConnectionError(f'Bad status code: {response.status}')
        data = json.loads(response.read().decode('utf-8'))
        return data.get('data', {})