import logging
import os
from logging.handlers import RotatingFileHandler
from datetime import datetime

class CryptoStreamFormatter(logging.Formatter):
    def format(self, record):
        record.crypto_tag = 'BTC-MOON' if record.levelno < 30 else 'HODL-CRASH'
        return super().format(record)

def get_crypto_logger(name: str = 'crypto-tracker-23') -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    
    if not os.path.exists('logs'):
        os.makedirs('logs')
        
    log_path = os.path.join('logs', f'trade_{datetime.now().strftime("%Y%m%d")}.log')
    
    # rotating file handler: 5MB per file, keep 3 backups
    handler = RotatingFileHandler(log_path, maxBytes=5*1024*1024, backupCount=3)
    formatter = CryptoStreamFormatter('%(asctime)s | %(crypto_tag)s | %(levelname)s | %(message)s')
    handler.setFormatter(formatter)
    
    if not logger.handlers:
        logger.addHandler(handler)
        console = logging.StreamHandler()
        console.setFormatter(formatter)
        logger.addHandler(console)
        
    return logger