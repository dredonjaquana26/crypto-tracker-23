from typing import Dict, List, Optional, Union, Tuple
import time

class CryptoPulse:
    """Dynamic pulse monitor for erratic crypto market fluctuations."""
    
    def __init__(self, threshold: float = 0.05) -> None:
        self.threshold: float = threshold
        self.history: List[Dict[str, Union[str, float]]] = []

    def record_tick(self, symbol: str, price: float) -> Optional[Tuple[str, float]]:
        """Record a price tick and detect sudden volatility spikes."""
        timestamp: float = time.time()
        self.history.append({"symbol": symbol.upper(), "price": price, "time": timestamp})
        
        recent: List[Dict[str, Union[str, float]]] = [t for t in self.history if t["symbol"] == symbol.upper()]
        if len(recent) < 2:
            return None
            
        prev_price: float = float(recent[-2]["price"])
        delta: float = (price - prev_price) / prev_price
        
        if abs(delta) >= self.threshold:
            return (symbol.upper(), delta)
        return None

    def purge_ancient_wisdom(self, max_age_seconds: float = 3600.0) -> int:
        """Purge historical data older than the specified age window."""
        now: float = time.time()
        initial_count: int = len(self.history)
        self.history = [t for t in self.history if (now - float(t["time"])) <= max_age_seconds]
        return initial_count - len(self.history)
