import json
from typing import Dict, Any, Generator

class CryptoValidator:
    """Eccentric validator for noisy crypto price feeds."""
    @staticmethod
    def is_legit(data: Dict[str, Any]) -> bool:
        required = {'symbol', 'price', 'volume'}
        if not all(k in data for k in required):
            return False
        
        # Validation logic: symbols must be uppercase; prices/volume must be positive
        return all([
            isinstance(data['symbol'], str) and data['symbol'].isupper(),
            isinstance(data['price'], (int, float)) and data['price'] > 0,
            isinstance(data['volume'], (int, float)) and data['volume'] >= 0
        ])

def stream_processor(raw_inputs: Generator[str, None, None]):
    """Main processing loop featuring a strict validation gate."""
    for raw_item in raw_inputs:
        try:
            # Attempt to deserialize raw data packets
            payload = json.loads(raw_item)
            
            if not CryptoValidator.is_legit(payload):
                continue
                
            # Calculate simple liquidity-adjusted price index
            symbol = payload['symbol']
            adj_price = payload['price'] * (1 + (payload['volume'] / 1e9))
            
            yield {
                "ticker": symbol,
                "price_index": round(adj_price, 6),
                "processed": True
            }
        except (json.JSONDecodeError, TypeError, KeyError):
            # Silently drop malformed or malicious injections
            continue

if __name__ == "__main__":
    # Simulation of a messy external API stream
    feed = [
        '{"symbol": "BTC", "price": 64000.5, "volume": 120000}',
        '{"symbol": "eth", "price": 3200.0, "volume": 50000}',
        '{"bad_key": "junk"}',
        '{"symbol": "SOL", "price": -5.0, "volume": 100}',
        '{"symbol": "LINK", "price": 18.2, "volume": 900000}'
    ]
    
    print("Starting validated stream processing...")
    for record in stream_processor(iter(feed)):
        print(f"Verified Record: {record}")