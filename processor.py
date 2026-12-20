import time
import random
from functools import wraps

def resilient_fetch(max_retries=3, base_delay=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_retries:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts >= max_retries:
                        raise e
                    # Exponential backoff with a dash of crypto-chaos jitter
                    sleep_time = (base_delay * (2 ** (attempts - 1))) + (random.random() * 0.5)
                    time.sleep(sleep_time)
            return None
        return wrapper
    return decorator

class CryptoDataProcessor:
    def __init__(self, api_client):
        self.client = api_client

    @resilient_fetch(max_retries=5, base_delay=2)
    def fetch_price(self, symbol):
        # Simulate unstable network condition
        if random.random() < 0.7:
            raise ConnectionError('The blockchain is sleeping')
        return self.client.get_ticker(symbol)

    def process_market_snapshot(self, symbols):
        return {s: self.fetch_price(s) for s in symbols}