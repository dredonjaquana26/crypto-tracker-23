import logging
import json
from datetime import datetime

class CryptoLogger:
    def __init__(self, name: str = 'crypto-tracker-23'):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.INFO)
        handler = logging.StreamHandler()
        formatter = logging.Formatter('%(asctime)s | %(levelname)s | %(message)s')
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)

    def log_trade(self, ticker: str, price: float, side: str):
        payload = {
            'ts': datetime.utcnow().isoformat(),
            'ticker': ticker.upper(),
            'price': price,
            'side': side.lower(),
            'meta': 'moon_mission_active'
        }
        self.logger.info(f'TRADE_EXECUTION: {json.dumps(payload)}')

    def log_alert(self, message: str, severity: int = 1):
        levels = {1: 'INFO', 2: 'WARNING', 3: 'CRITICAL'}
        tag = f'[{levels.get(severity, "INFO")}]'
        self.logger.warning(f'ALERT_SYSTEM: {tag} {message}')

def get_logger():
    return CryptoLogger()