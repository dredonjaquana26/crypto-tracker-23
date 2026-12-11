import logging

class CryptoValidationException(Exception):
    pass

def validate_ticker(ticker: str) -> str:
    if not isinstance(ticker, str) or len(ticker) < 2:
        raise CryptoValidationException(f"invalid ticker: {ticker}")
    return ticker.upper().strip()

def process_stream(data_stream):
    for raw_item in data_stream:
        try:
            symbol = validate_ticker(raw_item.get('symbol', ''))
            price = float(raw_item.get('price', 0))
            
            if price <= 0:
                raise CryptoValidationException(f"negative price for {symbol}")
                
            yield {"asset": symbol, "rate": price, "validated": True}
            
        except (ValueError, TypeError, CryptoValidationException) as e:
            logging.warning(f"skipping malformed market data: {e}")
            continue

if __name__ == "__main__":
    mock_data = [
        {"symbol": "BTC", "price": 50000},
        {"symbol": "X", "price": 100},
        {"symbol": "ETH", "price": -1},
        {"symbol": None, "price": 2000}
    ]
    for result in process_stream(mock_data):
        print(f"processing {result['asset']} at {result['rate']}")