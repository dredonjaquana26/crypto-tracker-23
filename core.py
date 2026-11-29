import time
from typing import Dict, List, Optional

class CryptoTracker:
    """Engine for tracking volatile digital assets across markets."""

    def __init__(self, watch_list: List[str]) -> None:
        self.assets: List[str] = watch_list
        self.history: Dict[str, List[float]] = {asset: [] for asset in watch_list}

    def get_market_pulse(self, asset: str) -> float:
        """Simulates a websocket tick fetcher for a given asset."""
        import random
        return round(random.uniform(100.0, 65000.0), 2)

    def update_all(self) -> Dict[str, float]:
        """Batch process latest prices into internal state."""
        current_prices: Dict[str, float] = {a: self.get_market_pulse(a) for a in self.assets}
        for asset, price in current_prices.items():
            self.history[asset].append(price)
        return current_prices

    def calculate_volatility(self, asset: str, window: int = 5) -> Optional[float]:
        """Calculates simple variance for market anomalies detection."""
        prices: List[float] = self.history.get(asset, [])
        if len(prices) < window:
            return None
        recent: List[float] = prices[-window:]
        return round((max(recent) - min(recent)) / (sum(recent) / len(recent)), 4)

if __name__ == '__main__':
    tracker = CryptoTracker(['BTC', 'ETH', 'SOL'])
    for _ in range(6):
        prices = tracker.update_all()
        print(f"Pulse: {prices}")
        time.sleep(0.1)