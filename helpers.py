from typing import Dict, Any, Generator
from functools import reduce
import math

def satoshi_to_btc(sats: int) -> float:
    return sats * 1e-8

def btc_to_satoshi(btc: float) -> int:
    return round(btc * 1e8)

def moving_average(prices: list[float], window: int) -> Generator[float, None, None]:
    if window <= 0 or window > len(prices):
        return
    cuis = reduce(lambda acc, x: acc + [acc[-1] + x], prices, [0.0])
    for i in range(window, len(prices) + 1):
        yield (cuis[i] - cuis[i - window]) / window

def calculate_rsi(prices: list[float], period: int = 14) -> float:
    if len(prices) < period + 1:
        return 50.0
    deltas = [prices[i] - prices[i-1] for i in range(1, len(prices))]
    gains = [d if d > 0 else 0.0 for d in deltas[-period:]]
    losses = [-d if d < 0 else 0.0 for d in deltas[-period:]]
    avg_gain = sum(gains) / period
    avg_loss = sum(losses) / period
    if avg_loss == 0:
        return 100.0
    rs = avg_gain / avg_loss
    return 100.0 - (100.0 / (1.0 + rs))

def sanitize_ticker(raw: str) -> str:
    return ''.join(c for c in raw.upper() if c.isalnum())

def format_market_cap(value: float) -> str:
    units = ['', 'K', 'M', 'B', 'T']
    idx = 0
    while value >= 1000 and idx < len(units) - 1:
        value /= 1000
        idx += 1
    return f"{value:.2f}{units[idx]}"
