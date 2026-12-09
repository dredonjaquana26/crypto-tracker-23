import time
import random
import functools
from typing import Callable, Any

def resilient_network_call(max_retries: int = 3, base_delay: float = 1.0):
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            last_exception = None
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as e:
                    last_exception = e
                    sleep_time = base_delay * (2 ** attempt) + random.uniform(0, 0.1)
                    time.sleep(sleep_time)
            raise last_exception
        return wrapper
    return decorator

def validate_transaction_signature(tx_data: dict) -> bool:
    required_fields = ['hash', 'signer', 'nonce']
    return all(field in tx_data for field in required_fields)

@resilient_network_call(max_retries=5, base_delay=0.5)
def fetch_chain_state(endpoint: str):
    # Simulate volatile network connection for crypto node
    if random.random() < 0.3:
        raise ConnectionError('Node connectivity failure')
    return {'status': 'synced', 'block': 999999}