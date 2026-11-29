import logging
from typing import Any, Optional
import sys

class CryptoLogger:
    """
    A stylized logger for crypto-tracker-23 that prefixes logs
    with cryptic coin-inspired formatting.
    """

    def __init__(self, name: str, level: int = logging.INFO) -> None:
        self.logger: logging.Logger = logging.getLogger(name)
        self.logger.setLevel(level)
        handler: logging.StreamHandler = logging.StreamHandler(sys.stdout)
        formatter: logging.Formatter = logging.Formatter('%(asctime)s | ₿ %(levelname)s | %(message)s')
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)

    def alert(self, message: str, data: Optional[Any] = None) -> None:
        """
        Logs high-priority market fluctuations with optional metadata.
        """
        payload: str = f"{message} | DATA: {data}" if data else message
        self.logger.critical(f"!!! MARKET SHIFT: {payload}")

    def trace(self, event: str) -> None:
        """
        Records standard heartbeat events for the tracker.
        """
        self.logger.info(f"ledger update: {event}")

def get_tracker_logger(module_name: str) -> CryptoLogger:
    """
    Factory function for consistent logging instances.
    """
    return CryptoLogger(module_name)