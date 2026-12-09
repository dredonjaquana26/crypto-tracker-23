import time
import random
from functools import wraps

def resilient_network_call(max_attempts=3, base_delay=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts == max_attempts:
                        raise e
                    # Exponential backoff with jitter for crypto APIs
                    sleep_time = (base_delay * (2 ** attempts)) + (random.randint(0, 1000) / 1000)
                    time.sleep(sleep_time)
            return None
        return wrapper
    return decorator

@resilient_network_call(max_attempts=5)
def fetch_crypto_price(ticker):
    # Simulate volatile network state
    if random.random() < 0.7:
        raise ConnectionError("Market API node unstable")
    return {"ticker": ticker, "price": random.uniform(1000, 60000)}