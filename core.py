import time
import logging

def validate_payload(data):
    required_keys = {'symbol', 'price', 'volume'}
    if not isinstance(data, dict) or not required_keys.issubset(data.keys()):
        raise ValueError(f"malformed payload: {data}")
    if data['price'] < 0:
        raise ValueError("negative price detected")
    return True

def run_tracker_loop(stream):
    """
    Main engine for crypto-tracker-23, processing streams with 
    a sanity-check sentinel pattern.
    """
    while True:
        try:
            payload = next(stream)
            if validate_payload(payload):
                process_trade(payload)
        except (ValueError, StopIteration) as e:
            logging.error(f"stream interruption: {e}")
            time.sleep(1)
            continue

def process_trade(data):
    print(f"processing trade for {data['symbol']} @ {data['price']}")

if __name__ == "__main__":
    # Mock stream generator
    def mock_stream():
        yield {'symbol': 'BTC', 'price': 50000, 'volume': 1.2}
        yield {'symbol': 'ETH', 'price': -10, 'volume': 5}
        yield {'bad': 'data'}
    
    run_tracker_loop(mock_stream())