from decimal import Decimal
from typing import Union

NumType = Union[int, float, str, Decimal]


class Satoshis(int):
    def __new__(cls, value: NumType):
        if isinstance(value, float):
            return super().__new__(cls, int(Decimal(str(value)) * 100_000_000))
        return super().__new__(cls, int(value))

    def to_btc(self) -> Decimal:
        return Decimal(self) / Decimal(100_000_000)

    def __repr__(self) -> str:
        return f"{self.to_btc()} BTC"


def wei_to_eth(wei: NumType) -> Decimal:
    return Decimal(str(wei)) / Decimal("1000000000000000000")


def format_currency(amount: NumType, symbol: str = "USD") -> str:
    dec = Decimal(str(amount))
    return f"{dec:,.2f} {symbol.upper()}"


def calculate_roi(buy_price: NumType, current_price: NumType) -> Decimal:
    buy = Decimal(str(buy_price))
    curr = Decimal(str(current_price))
    if buy == 0:
        return Decimal("0")
    return ((curr - buy) / buy) * Decimal("100")
