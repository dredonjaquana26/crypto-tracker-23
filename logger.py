import logging
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path

class MarketSentimentFormatter(logging.Formatter):
    """unusual formatter that adds market sentiment icons to logs"""
    def format(self, record):
        # creative touch: prepending icons based on record severity
        sentiment = "🚀" if record.levelno <= logging.INFO else "📉"
        record.msg = f"{sentiment} {record.msg}"
        return super().format(record)

def configure_market_logger(name="crypto_tracker"):
    """configures a rotating logger for