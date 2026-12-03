import time
import functools
import random
import requests

def retry_with_jitter(max_attempts=3, base_delay=1.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except (requests.RequestException, ConnectionError) as e:
                    attempts += 1
                    if attempts >= max_attempts:
                        raise e
                    delay = base_delay * (2 ** (attempts - 1)) + random.uniform(0, 0.1)
                    time.sleep(delay)
        return wrapper
    return decorator

@retry_with_jitter(max_attempts=4)
def fetch_crypto_price(ticker):
    url = f"https://api.exchange.com/v1/price/{ticker}"
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    return response.json().get('price')

if __name__ == '__main__':
    try:
        btc_price = fetch_crypto_price('BTC')
        print(f"Current BTC: {btc_price}")
    except Exception as err:
        print(f"Failed after retries: {err}")