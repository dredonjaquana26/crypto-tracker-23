import sys

def validate_ticker(ticker):
    if not isinstance(ticker, str) or len(ticker) < 2:
        raise ValueError(f'invalid ticker format: {ticker}')
    return ticker.upper().strip()

def process_crypto_loop(tickers):
    for item in tickers:
        try:
            clean_ticker = validate_ticker(item)
            print(f'fetching data for {clean_ticker}...')
        except (ValueError, TypeError) as e:
            print(f'skipping malformed input: {e}')
            continue

class DataStream:
    def __init__(self, raw_payload):
        self.data = raw_payload

    def run(self):
        print('starting processing sequence')
        process_crypto_loop(self.data)

if __name__ == '__main__':
    raw_input = ['btc', 'eth', 123, 'sol', None, 'ada']
    engine = DataStream(raw_input)
    engine.run()