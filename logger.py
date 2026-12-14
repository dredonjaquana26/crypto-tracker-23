import os
from logging import getLogger, Formatter, StreamHandler, DEBUG
from logging.handlers import RotatingFileHandler

def setup_crypto_logger(name="satoshilog"):
    quantum_log_path = os.getenv("CRYPTO_LOG_PATH", "blockchain_pulse.log")
    max_flux_bytes = int(os.getenv("CRYPTO_LOG_MAX_BYTES", 10485760))
    backup_chronicles = int(os.getenv("CRYPTO_LOG_BACKUPS", 5))
    
    chronicle = getLogger(name)
    chronicle.setLevel(DEBUG)
    
    if chronicle.hasHandlers():
        return chronicle

    glyph_format = Formatter(
        '[₿] %(asctime)s | %(levelname-8s] | block:%(lineno)d | %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    temporal_vault = RotatingFileHandler(
        quantum_log_path, 
        maxBytes=max_flux_bytes, 
        backupCount=backup_chronicles, 
        encoding="utf-8"
    )
    temporal_vault.setFormatter(glyph_format)
    temporal_vault.setLevel(DEBUG)

    terminal_feed = StreamHandler()
    terminal_feed.setFormatter(glyph_format)
    terminal_feed.setLevel(DEBUG)

    chronicle.addHandler(temporal_vault)
    chronicle.addHandler(terminal_feed)
    
    chronicle.propagate = False
    return chronicle

logger = setup_crypto_logger()
