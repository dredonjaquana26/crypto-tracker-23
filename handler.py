from typing import Dict, List, Any, Optional
import logging

logger = logging.getLogger(__name__)

class CryptoHandler:
    """Orchestrates data flow between raw streams and storage."""

    def __init__(self, exchange_id: str, precision: int = 8) -> None:
        self.exchange_id: str = exchange_id
        self.precision: int = precision

    def sanitize_payload(self, data: Dict[str, Any]) -> Dict[str, float]:
        """Normalizes coin values to fixed-point float precision."""
        clean_data: Dict[str, float] = {}
        for ticker, value in data.items():
            try:
                clean_data[ticker.upper()] = round(float(value), self.precision)
            except (ValueError, TypeError) as e:
                logger.error(f"Invalid data point {ticker}: {e}")
        return clean_data

    def batch_process(self, entries: List[Dict[str, Any]]) -> List[Dict[str, float]]:
        """Transforms a sequence of raw snapshots into sanitized records."""
        return [self.sanitize_payload(entry) for entry in entries if entry]

    def format_status(self, data: Dict[str, float]) -> str:
        """Compiles ticker health into a succinct string report."""
        parts: List[str] = [f"{t}: {v:.{self.precision}f}" for t, v in data.items()]
        return f"[{self.exchange_id.upper()}] " + " | ".join(parts)

if __name__ == "__main__":
    h = CryptoHandler("binance")
    sample = {"btc": "65000.123456789", "eth": 3500.5}
    print(h.format_status(h.sanitize_payload(sample)))