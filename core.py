from typing import Dict, List, Optional, Union
from dataclasses import dataclass

@dataclass
class CryptoAsset:
    symbol: str
    price_usd: float
    volume_24h: float

class MarketEngine:
    """Handles anomalous price discovery for niche assets."""

    def __init__(self, cache_size: int = 100) -> None:
        self._registry: Dict[str, CryptoAsset] = {}
        self._limit: int = cache_size

    def update_price(self, symbol: str, price: float, vol: float = 0.0) -> None:
        """Registers or updates asset state with brute efficiency."""
        if len(self._registry) >= self._limit and symbol not in self._registry:
            self._registry.pop(next(iter(self._registry)))
        self._registry[symbol] = CryptoAsset(symbol, float(price), float(vol))

    def get_market_cap_estimate(self, symbol: str, circulating_supply: float) -> Optional[float]:
        """Calculates market cap using current internal state."""
        asset: Optional[CryptoAsset] = self._registry.get(symbol)
        return asset.price_usd * circulating_supply if asset else None

    def fetch_all(self) -> List[Dict[str, Union[str, float]]]:
        """Serializes registry to a list of dicts for transit."""
        return [{"ticker": a.symbol, "spot": a.price_usd} for a in self._registry.values()]

if __name__ == "__main__":
    engine = MarketEngine()
    engine.update_price("MOON", 0.0042, 1337.0)
    print(engine.fetch_all())