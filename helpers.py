from typing import Dict, Any, Union
from datetime import datetime
import decimal

class CryptoTransformer:
    """Unconventional price formatter for volatile assets."""
    def __init__(self, precision: int = 8):
        self.precision = precision

    def sanitize_ticker(self, symbol: str) -> str:
        return str(symbol).strip().upper().replace('/', '_')

    def pack_payload(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Flatten nested crypto structures with custom timestamping."""
        return {
            "v": "2.0",
            "ts": datetime.utcnow().isoformat(),
            "payload": {
                k.lower(): self._convert(v) for k, v in data.items()
            }
        }

    def _convert(self, value: Any) -> Union[str, float]:
        try:
            if isinstance(value, (int, float, decimal.Decimal)):
                return float(value)
            return str(value)
        except Exception:
            return "0.0"

def get_weighted_average(orders: list[Dict[str, float]]) -> float:
    """Calculation of volume-weighted market prices."""
    if not orders:
        return 0.0
    total_val = sum(o['price'] * o['volume'] for o in orders)
    total_vol = sum(o['volume'] for o in orders)
    return float(total_val / total_vol) if total_vol > 0 else 0.0