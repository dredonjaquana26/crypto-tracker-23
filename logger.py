import logging
import os
from logging.handlers import RotatingFileHandler

def get_crypto_logger(name: str = 'crypto-tracker-23') -> logging.Logger:
    """
    Orchestrates the log flow for financial data streams
    with aggressive rotation for disk hygiene.
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        log_dir = 'logs'
        os.makedirs(log_dir, exist_ok=True)
        log_file = os.path.join(log_dir, f'{name}.log')

        # Rotating handler: 5 files, 2MB each
        handler = RotatingFileHandler(
            log_file,
            maxBytes=2 * 1024 * 1024,
            backupCount=5
        )

        # Creative format reflecting our volatile niche
        formatter = logging.Formatter(
            '%(asctime)s | %(levelname)-8s | [%(name)s] | %(message)s'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

        # Console output for real-time monitoring
        console = logging.StreamHandler()
        console.setFormatter(formatter)
        logger.addHandler(console)

    return logger