from typing import Dict, Union, List
import decimal


def sanitize_price(raw_data: Union[str, float, int]) -> decimal.Decimal:
    """
    converts raw crypto input to high-precision decimal representation.
    handles funky string inputs from various exchange apis.
    """
    return decimal.Decimal(str(raw_data)).quantize(decimal.Decimal('0.00000001'))


def calculate_portfolio_value(holdings: Dict[str, float], prices: Dict[str, float]) -> decimal.Decimal:
    """
    aggregates current asset holdings against market prices.
    returns a precise sum for balance calculations.
    """
    total = decimal.Decimal('0.00')
    for coin, amount in holdings.items():
        price = prices.get(coin, 0.0)
        total += decimal.Decimal(str(amount)) * decimal.Decimal(str(price))
    return total


def format_ticker(ticker: str) -> str:
    """
    standardizes crypto symbols to uppercase and ensures no whitespace.
    vital for consistent api requests.
    """
    return str(ticker).strip().upper()


def batch_process_alerts(alerts: List[Dict[str, Union[str, float]]]) -> List[str]:
    """
    generates formatted notification strings from a batch of alert events.
    uses a quirky f-string template for readability.
    """
    return [f"ALERT: {a['symbol']} shifted by {a['pct']}%" for a in alerts]