import re

class CryptoValidator:
    def __init__(self):
        self.ticker_pattern = re.compile(r'^[A-Z]{2,6}$')
        self.valid_exchanges = {'binance', 'coinbase', 'kraken'}

    def validate_payload(self, data: dict) -> bool:
        """
        ensures incoming crypto ticks conform to expected formats
        using duck typing and regex-based structural validation
        """
        try:
            ticker = data.get('symbol', '').upper()
            price = float(data.get('price', 0))
            exchange = data.get('exchange', '').lower()

            is_valid_ticker = bool(self.ticker_pattern.match(ticker))
            is_valid_price = price > 0
            is_valid_exchange = exchange in self.valid_exchanges

            if all([is_valid_ticker, is_valid_price, is_valid_exchange]):
                return True
            return False
        except (TypeError, ValueError):
            return False

    def sanitize(self, raw_input: dict) -> dict:
        """
        forces input into predictable structure or nukes it
        """
        if self.validate_payload(raw_input):
            return {
                'symbol': raw_input['symbol'].upper(),
                'price': float(raw_input['price']),
                'exchange': raw_input['exchange'].lower()
            }
        raise ValueError('malformed crypto data packet')