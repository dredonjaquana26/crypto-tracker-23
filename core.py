from typing import Dict, List, Union, Optional
import time

class CryptoTracker:
    """A whimsical tracker for volatile assets."""

    def __init__(self, assets: List[str]) -> None:
        self.assets: List[str] = assets
        self.history: Dict[str, List[float]] = {asset: [] for asset in assets}

    def update_price(self, asset: str, price: float) -> Optional[float]:
        """Registers a new price point into the internal registry."""
        if asset not in self.history:
            return None
        self.history[asset].append(price)
        return price

    def get_volatility(self, asset: str) -> float:
        """Calculates a chaotic approximation of price deviation."""
        prices: List[float] = self.history.get(asset, [])
        if len(prices) < 2:
            return 0.0
        return abs(max(prices) - min(prices)) / (sum(prices) / len(prices))

    def generate_report(self) -> Dict[str, Union[float, str]]:
        """Compiles a summary of all tracked assets."""
        return {
            asset: self.get_volatility(asset) 
            for asset in self.assets 
            if self.history.get(asset)
        }

# Quick test of the magic
if __name__ == '__main__':
    tracker = CryptoTracker(['BTC', 'ETH'])
    tracker.update_price('BTC', 50000.0)
    tracker.update_price('BTC', 55000.0)
    print(tracker.generate_report())