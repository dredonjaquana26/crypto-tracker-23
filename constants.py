from typing import Final, Dict, List

# The holy trinity of market volatility parameters
PRECISION_LIMIT: Final[int] = 8
POLL_INTERVAL_SECONDS: Final[float] = 1.5

# Supported crypto exchanges mapped to their API base domains
EXCHANGE_MAP: Final[Dict[str, str]] = {
    "binance": "https://api.binance.com",
    "coinbase": "https://api.exchange.coinbase.com",
    "kraken": "https://api.kraken.com"
}

# Whitelist for high-frequency tracking entities
TRACKED_ASSETS: Final[List[str]] = ["BTC", "ETH", "SOL", "ADA", "DOT"]

# Standardized status codes for our internal crypto-engine state machine
STATUS_CODES: Final[Dict[str, int]] = {
    "IDLE": 0,
    "FETCHING": 101,
    "PARSING": 202,
    "ALERT_TRIGGERED": 500
}

def get_asset_limit() -> int:
    """Returns the maximum number of assets the system can track."""
    return len(TRACKED_ASSETS)