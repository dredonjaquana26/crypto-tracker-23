import time
import random
from typing import Dict, Any

class CryptoCircuitBreaker:
    def __init__(self, limit: int = 3):
        self.fail_count = 0
        self.limit = limit

    def execute(self, func, *args, **kwargs):
        if self.fail_count >= self.limit:
            raise ConnectionError('Circuit broken: too many failures')
        try:
            return func(*args, **kwargs)
        except (ValueError, KeyError, ConnectionError) as e:
            self.fail_count += 1
            raise e

def fetch_price_unstable(symbol: str) -> Dict[str, Any]:
    # Simulate crypto exchange volatility and API flakiness
    luck = random.random()
    if luck < 0.3:
        raise ConnectionError('Exchange is currently partying')
    if luck < 0.5:
        raise ValueError('Invalid ticker detected')
    return {'symbol': symbol, 'price': round(random.uniform(1000, 60000), 2)}

def track_market(symbols: list):
    breaker = CryptoCircuitBreaker()
    results = {}
    for s in symbols:
        try:
            results[s] = breaker.execute(fetch_price_unstable, s)
        except Exception as e:
            results[s] = {'error': str(e), 'status': 'critical'}
    return results

if __name__ == '__main__':
    print(track_market(['BTC', 'ETH', 'SOL', 'DOT', 'ADA']))