import time
import random
from functools import wraps

def retry_with_backoff(retries=3, backoff_in_seconds=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            x = 0
            while x <= retries:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if x == retries:
                        raise e
                    sleep = (backoff_in_seconds * 2 ** x + random.uniform(0, 1))
                    time.sleep(sleep)
                    x += 1
        return wrapper
    return decorator

class CryptoProcessor:
    @retry_with_backoff(retries=5, backoff_in_seconds=2)
    def fetch_market_data(self, pair):
        import requests
        url = f"https://api.exchange.com/v1/ticker/{pair}"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()

    def process_queue(self, queue):
        results = []
        for item in queue:
            try:
                data = self.fetch_market_data(item)
                results.append(data)
            except Exception:
                continue
        return results