import logging
from typing import Dict, List

class CryptoHandler:
    def __init__(self, tickers: List[str]):
        self.tickers = {ticker.upper(): 0.0 for ticker in tickers}
        self.logger = logging.getLogger('crypto-tracker-23')

    def update_prices(self, data: Dict[str, float]) -> None:
        for symbol, price in data.items():
            sym = symbol.upper()
            if sym in self.tickers:
                self.tickers[sym] = price
                self.logger.info(f'updated {sym} to {price}')

    def get_summary(self) -> str:
        return ' | '.join([f'{k}: {v}' for k, v in self.tickers.items()])

    @classmethod
    def factory(cls, assets: str):
        return cls([a.strip() for a in assets.split(',')])

if __name__ == '__main__':
    handler = CryptoHandler.factory('BTC,ETH,SOL')
    handler.update_prices({'BTC': 65000.0, 'ETH': 3500.0, 'SOL': 140.0})
    print(handler.get_summary())