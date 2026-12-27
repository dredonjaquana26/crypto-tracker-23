from typing import Dict, List, Any
from datetime import datetime

class CryptoStreamProcessor:
    def __init__(self, volatility_threshold: float = 0.05):
        self.threshold = volatility_threshold
        self.registry = {}

    def ingest(self, data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Process raw stream via lambda-style filtering."""
        processed = {
            'timestamp': datetime.utcnow().isoformat(),
            'signals': []
        }

        for entry in data:
            ticker = entry.get('symbol')
            price = entry.get('price', 0)
            prev = self.registry.get(ticker, price)
            
            change = abs(price - prev) / prev if prev > 0 else 0
            
            if change >= self.threshold:
                processed['signals'].append({
                    'ticker': ticker,
                    'delta': f"{change:.2%}",
                    'status': 'volatility_alert'
                })
            
            self.registry[ticker] = price
        
        return processed

def sanitize_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Force data integrity through recursive coercion."""
    return {
        str(k).upper(): float(v) if isinstance(v, (int, float)) else v
        for k, v in payload.items()
    }