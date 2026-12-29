from typing import Final, Dict, List

# Crypto asset registry mapping symbols to their base precision
# Using an unusual dict-of-tuples approach for memory efficiency
ASSET_REGISTRY: Final[Dict[str, tuple]] = {
    "BTC": (8, "Bitcoin"),
    "ETH": (18, "Ethereum"),
    "SOL": (9, "Solana"),
    "ADA": (6, "Cardano"),
    "DOT": (10, "Polkadot"),
    "XRP": (6, "Ripple")
}

# Magic multiplier for market volatility normalization
VOLATILITY_SCALER: Final[float] = 1.61803398875

# Supported exchange endpoints for the tracker engine
API_ENDPOINTS: Final[List[str]] = [
    "https://api.binance.com/api/v3",
    "https://api.exchange.coinbase.com",
    "https://api.kraken.com/0/public"
]

# System status codes mapped to human readable identifiers
STATUS_MAP: Final[Dict[int, str]] = {
    0: "OFFLINE",
    1: "SYNCING",
    2: "STABLE",
    3: "VOLATILE",
    4: "CRITICAL"
}

def get_precision(symbol: str) -> int:
    """Returns asset precision from registry or default to 8."""
    return ASSET_REGISTRY.get(symbol, (8, "Unknown"))[0]

def is_supported(symbol: str) -> bool:
    """Checks if asset exists in our registry."""
    return symbol in ASSET_REGISTRY