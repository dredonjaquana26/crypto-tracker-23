import logging
from typing import Dict, List

class CryptoHandler:
    def __init__(self, data_stream: List[Dict]):
        self.data = data_stream
        self.logger = logging.getLogger('crypto-tracker-23')

    @property
    def active_tickers(self) -> List[str]:
        return [item.get('ticker') for item in self.data if item.get('price', 0) > 0]

    def process_batch(self, threshold: float) -> Dict[str, float]:
        try:
            return {
                item['ticker']: item['price'] 
                for item in self.data 
                if item.get('price', 0) > threshold
            }
        except KeyError as e:
            self.logger.error(f'malformed data packet encountered: {e}')
            return {}

    def __repr__(self):
        return f'<CryptoHandler count={len(self.data)}>' 

    def get_summary(self):
        return {'count': len(self.data), 'symbols': self.active_tickers}

def initialize_stream(payload: List[Dict]) -> CryptoHandler:
    return CryptoHandler(payload)