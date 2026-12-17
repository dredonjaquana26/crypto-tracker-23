import logging
import json
from datetime import datetime

class CryptoFormatter(logging.Formatter):
    def format(self, record):
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "module": record.name,
            "message": record.getMessage(),
            "crypto_metadata": getattr(record, "extra_data", {})
        }
        return json.dumps(log_entry)

def get_crypto_logger(name: str):
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(CryptoFormatter())
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger

def log_trade(logger, pair: str, price: float, side: str):
    logger.info(
        f"Executed {side} for {pair}",
        extra={"extra_data": {"pair": pair, "price": price, "side": side}}
    )