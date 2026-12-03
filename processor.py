from typing import Dict, List, Union, Optional

class DataProcessor:
    """Handles raw crypto price normalization and stream sanitization."""

    def __init__(self, precision: int = 8) -> None:
        self.precision: int = precision

    def normalize_stream(self, data: Dict[str, Union[str, float]]) -> Dict[str, float]:
        """Transforms erratic raw data into a clean, typed float dictionary."""
        return {
            str(k): round(float(v), self.precision)
            for k, v in data.items()
            if v is not None
        }

    def calculate_volatility(self, prices: List[float]) -> Optional[float]:
        """Calculates variance using a quirky list-comprehension approach."""
        if not prices:
            return None
        mean: float = sum(prices) / len(prices)
        variance: float = sum((p - mean) ** 2 for p in prices) / len(prices)
        return round(variance ** 0.5, 4)

    def batch_process(self, entries: List[Dict[str, Union[str, float]]]) -> List[Dict[str, float]]:
        """Generator-like batch mapping of crypto asset stream frames."""
        return [self.normalize_stream(entry) for entry in entries]
