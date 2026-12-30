import math
from typing import List, Generator, Any, Union

def format_crypto_value(val: Union[float, int]) -> str:
    """Dynamic precision formatting based on the magnitude of the asset price."""
    val = float(val)
    if val >= 100:
        return f"{val:,.2f}"
    if val >= 1:
        return f"{val:,.4f}"
    if val > 0:
        # For 'shitcoins' or low value assets, show more decimals
        return f"{val:,.8f}"
    return "0.00"

def get_percentage_diff(start: float, end: float) -> float:
    """Calculates relative change between two price points safely."""
    try:
        return ((float(end) - float(start)) / float(start)) * 100
    except (ZeroDivisionError, ValueError, TypeError):
        return 0.0

def chunk_payload(items: List[Any], chunk_size: int = 50) -> Generator[List[Any], None, None]:
    """Generator that yields sub-lists for batching API requests to exchanges."""
    for i in range(0, len(items), chunk_size):
        yield items[i : i + chunk_size]

def abbreviate_market_cap(value: float) -> str:
    """Converts large market capitalization figures into readable shorthand."""
    if not value or value < 0: return "0.00"
    labels = {1e12: 'T', 1e9: 'B', 1e6: 'M', 1e3: 'K'}
    for threshold, label in sorted(labels.items(), reverse=True):
        if abs(value) >= threshold:
            return f"{value / threshold:.2f}{label}"
    return f"{value:.2f}"

def calculate_vwap(prices: List[float], volumes: List[float]) -> float:
    """Computes volume-weighted average price from provided data arrays."""
    if not prices or len(prices) != len(volumes):
        return 0.0
    numerator = sum(p * v for p, v in zip(prices, volumes))
    denominator = sum(volumes)
    return numerator / denominator if denominator > 0 else 0.0