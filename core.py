import time
import random

class CryptoError(Exception): pass

def fetch_price(symbol):
    if random.random() < 0.2:
        raise ConnectionError("node synchronization drift detected")
    if symbol != "BTC":
        raise ValueError(f"unsupported asset: {symbol}")
    return 65000.0

def monitor_market(symbols, retries=3):
    state = {}
    for symbol in symbols:
        attempt = 0
        while attempt < retries:
            try:
                state[symbol] = fetch_price(symbol)
                break
            except (ConnectionError, ValueError) as e:
                attempt += 1
                if isinstance(e, ValueError):
                    state[symbol] = "VOID"
                    break
                if attempt == retries:
                    state[symbol] = "OFFLINE"
                else:
                    time.sleep(0.1 * attempt)
    return state

if __name__ == '__main__':
    assets = ["BTC", "ETH", "SOL"]
    data = monitor_market(assets)
    print(f"market state snapshot: {data}")