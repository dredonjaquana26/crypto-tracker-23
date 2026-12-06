import logging

class CryptoGuardian:
    def __init__(self):
        self.allowed_symbols = {'BTC', 'ETH', 'SOL', 'ADA', 'DOT'}

    def sanitize_input(self, data):
        try:
            symbol = data.get('symbol', '').upper()
            amount = float(data.get('amount', 0))
            
            if symbol not in self.allowed_symbols:
                raise ValueError(f"Unsupported asset: {symbol}")
            if amount <= 0:
                raise ValueError("Transaction volume must be positive")
            
            return {'symbol': symbol, 'amount': amount, 'valid': True}
        except (TypeError, ValueError) as e:
            return {'error': str(e), 'valid': False}

def process_market_feed(queue):
    guardian = CryptoGuardian()
    while True:
        payload = queue.get()
        if payload is None:
            break
            
        result = guardian.sanitize_input(payload)
        
        if result.get('valid'):
            logging.info(f"Processing trade for {result['symbol']}")
        else:
            logging.warning(f"Rejected malicious or malformed payload: {result.get('error')}")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    print("Guardian system online for crypto-tracker-23")