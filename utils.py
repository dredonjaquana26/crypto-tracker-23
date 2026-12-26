from functools import reduce
from typing import Dict, Any, List, Union

class Satoshis(int):
    def __repr__(self) -> str:
        return f"{self / 1e8:.8f} BTC"

def _safe_float(val: Any) -> float:
    try:
        return float(val)
    except (TypeError, ValueError):
        return 0.0

class CryptoMatrix:
    def __init__(self, raw_ticks: List[Dict[str, Any]]):
        self._ticks = raw_ticks

    def __matmul__(self, other: 'CryptoMatrix') -> Dict[str, float]:
        combined = self._ticks + other._ticks
        return self.aggregate(combined)

    @staticmethod
    def aggregate(ticks: List[Dict[str, Any]]) -> Dict[str, float]:
        return reduce(
            lambda acc, tick:
            {**acc, tick.get('symbol', 'UNKNOWN'): acc.get(tick.get('symbol', 'UNKNOWN'), 0.0) + _safe_float(tick.get('price'))},
            ticks,
            {}
        )

def distill_orderbook(book: Dict[str, List[List[Any]]]) -> Dict[str, Union[float, Satoshis]]:
    bids = book.get('bids', [])
    asks = book.get('asks', [])
    
    best_bid = max((_safe_float(b[0]) for b in bids), default=0.0)
    best_ask = min((_safe_float(a[0]) for a in asks), default=0.0)
    spread = max(0.0, best_ask - best_bid)
    
    total_bid_vol = sum(Satoshis(int(_safe_float(b[1]) * 1e8)) for b in bids)
    
    return {
        "best_bid": best_bid,
        "best_ask": best_ask,
        "spread": spread,
        "liquidity_depth": total_bid_vol
    }
