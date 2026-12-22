import logging
from logging.handlers import RotatingFileHandler
import sys

class LedgerFormatter(logging.Formatter):
    """Custom formatter representing log entries as chain blocks."""
    def format(self, record):
        level_icon = {
            'DEBUG': '\ud83d\udd0d',
            'INFO': '\ud83d\udcc4',
            'WARNING': '\u26a0\ufe0f',
            'ERROR': '\ud83d\udea8',
            'CRITICAL': '\ud83d\udc80'
        }.get(record.levelname, '\ud83d\udcdd')
        record.msg = f"[{level_icon}] {record.msg}"
        return super().format(record)

def initialize_blockchain_logger(filename="node_activity.log"):
    """Sets up a rotating logger with specific crypto-ledger styling."""
    logger = logging.getLogger("crypto_tracker_23")
    logger.setLevel(logging.DEBUG)

    if logger.hasHandlers():
        logger.handlers.clear()

    # Rotation logic: 2MB per file, keeping 7 historical cycles
    file_handler = RotatingFileHandler(
        filename,
        maxBytes=2 * 1024 * 1024,
        backupCount=7,
        encoding='utf-8'
    )

    stream_handler = logging.StreamHandler(sys.stdout)

    fmt_str = "%(asctime)s | %(levelname)-8s | %(module)s:%(funcName)s -> %(message)s"
