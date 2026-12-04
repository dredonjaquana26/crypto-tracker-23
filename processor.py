import time
import random
from functools import wraps

def retry_with_backoff(retries=3, backoff_in_seconds=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            x = 0
            while True:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if x == retries:
                        raise e
                    sleep_time = (backoff_in_seconds * (2 ** x) + random.uniform(0, 1))
                    time.sleep(sleep_time)
                    x += 1
        return wrapper
    return decorator

class CryptoDataProcessor:
    def __init__(self, source_name):
        self.source = source_name

    @retry_with_backoff(retries=5, backoff_in_seconds=0.5)
    def fetch_market_price(self, ticker):
        # Simulated volatile network environment
        if random.random() < 0.7:
            raise ConnectionError(f"Node sync failure for {ticker}")
        return {"ticker": ticker, "price": random.uniform(1000, 60000)}

if __name__ == "__main__":
    proc = CryptoDataProcessor("binance-stream")
    data = proc.fetch_market_price("BTC")
    print(f"Processing price: {data}")