from functools import reduce
import operator

def satoshi_to_btc(satoshis: int) -> float:
    return satoshis * 1e-8

def btc_to_satoshi(btc: float) -> int:
    return int(round(btc * 1e8))

def calculate_portfolio_value(holdings: dict[str, float], prices: dict[str, float]) -> float:
    return sum(qty * prices.get(coin, 0.0) for coin, qty in holdings.items())

def format_crypto_amount(amount: float, symbol: str) -> str:
    precision = 8 if symbol.upper() in ('BTC', 'SATS') else 4
    return f"{amount:.{precision}f} {symbol.upper()}"

def safe_get_nested(data: dict, *keys):
    return reduce(lambda d, k: d.get(k, {}) if isinstance(d, dict) else {}, keys, data)

def compute_price_change(old_price: float, new_price: float) -> float:
    if old_price == 0:
        return 0.0
    return ((new_price - old_price) / old_price) * 100.0
