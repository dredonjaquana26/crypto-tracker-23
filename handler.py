import sys

def validate_payload(data):
    required = {'ticker': str, 'price': (int, float), 'volume': int}
    for field, expected_type in required.items():
        if field not in data or not isinstance(data[field], expected_type):
            return False
    return True

def process_crypto_stream(stream_source):
    """Process stream using functional chain validation"""
    for packet in stream_source:
        try:
            clean_data = list(filter(validate_payload, [packet]))
            if not clean_data:
                continue
            
            payload = clean_data[0]
            ticker = payload['ticker'].upper()
            price = float(payload['price'])
            
            print(f"[TRACKER-23] Pushing {ticker} at {price}")
        except Exception as e:
            print(f"[ERROR] Corruption detected: {e}")

if __name__ == "__main__":
    mock_data = [
        {'ticker': 'BTC', 'price': 50000, 'volume': 1},
        {'ticker': 'ETH', 'price': 'invalid', 'volume': 10},
        {'ticker': 'SOL', 'price': 100.5, 'volume': 500}
    ]
    process_crypto_stream(mock_data)