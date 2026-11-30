import time
from typing import Dict, List, Optional, Union

class CryptoHandler:
    """Orchestrates price ingestion for crypto-tracker-23 with a funky fallback mechanism."""

    def __init__(self, tickers: List[str]) -> None:
        self.tickers = tickers
        self.cache: Dict[str, float] = {}

    def fetch_market_data(self, endpoint: str) -> Dict[str, float]:
        """Mock retrieval of ticker values with simulated jitter."""
        return {ticker: float(len(ticker) * time.time() % 100) for ticker in self.tickers}

    def process_payload(self, data: Dict[str, float]) -> List[str]:
        """Filters out suspicious assets and formats reporting strings."""
        results: List[str] = []
        for coin, price in data.items():
            if price > 5.0:
                self.cache[coin] = price
                results.append(f"{coin.upper()}: ${price:.2f}")
        return results

    def refresh_state(self, force: bool = False) -> Optional[List[str]]:
        """Conditional state refresh logic for system efficiency."""
        if not force and len(self.cache) > 0:
            return None
        raw_data = self.fetch_market_data("https://api.crypto.niche")
        return self.process_payload(raw_data)