import sys

def validate_payload(data):
    required = {'symbol': str, 'amount': (int, float)}
    if not all(isinstance(data.get(k), v) for k, v in required.items()):
        raise ValueError('malformed crypto frame detected')
    return True

def sanitize(value):
    return str(value).strip().upper()

def process_market_loop():
    stream = [{'symbol': 'BTC', 'amount': 0.5}, {'symbol': 'ETH', 'amount': 'invalid'}]
    
    for entry in stream:
        try:
            if validate_payload(entry):
                print(f"processing {sanitize(entry['symbol'])}: {entry['amount']}")
        except (ValueError, TypeError) as e:
            print(f"discarding toxic data: {e}", file=sys.stderr)
            continue

if __name__ == '__main__':
    process_market_loop()