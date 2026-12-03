import re

class CryptoValidator:
    def __init__(self):
        self.valid_symbols = re.compile(r'^[A-Z]{2,6}$')

    def validate_payload(self, data: dict) -> bool:
        try:
            symbol = data.get('symbol', '').upper()
            price = float(data.get('price', 0))
            if not self.valid_symbols.match(symbol) or price <= 0:
                return False
            return True
        except (ValueError, TypeError):
            return False

    @staticmethod
    def sanitize_input(user_input: str) -> str:
        return ''.join(char for char in user_input if char.isalnum())

def enforce_schema(data_packet):
    validator = CryptoValidator()
    if not validator.validate_payload(data_packet):
        raise ValueError(f"Invalid crypto packet rejected: {data_packet}")
    return {
        "symbol": validator.sanitize_input(data_packet['symbol']),
        "price": float(data_packet['price']),
        "status": "validated"
    }