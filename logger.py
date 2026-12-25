import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

class CryptoLogger:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(CryptoLogger, cls).__new__(cls)
        return cls._instance

    def __init__(self, name='crypto-tracker-23', log_path='logs/app.log'):
        if hasattr(self, '_initialized'):
            return
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.INFO)
        
        Path(log_path).parent.mkdir(parents=True, exist_ok=True)
        
        formatter = logging.Formatter('%(asctime)s | %(levelname)-8s | %(message)s')
        
        handler = RotatingFileHandler(
            log_path, 
            maxBytes=2*1024*1024, 
            backupCount=5
        )
        handler.setFormatter(formatter)
        
        if not self.logger.handlers:
            self.logger.addHandler(handler)
        
        self._initialized = True

    def get_logger(self):
        return self.logger

log = CryptoLogger().get_logger()