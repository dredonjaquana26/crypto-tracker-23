class CryptoTrackerError(Exception):
    """Base exception for crypto-tracker-23."""
    pass

class PhantomAssetError(CryptoTrackerError):
    def __init__(self, symbol: str):
        super().__init__(f"Asset {symbol} exists only in parallel dimension.")

class LiquidVacuumError(CryptoTrackerError):
    def __init__(self, exchange: str):
        super().__init__(f"Order book for {exchange} swallowed by black hole.")

class TimeDilatedPriceError(CryptoTrackerError):
    def __init__(self, timestamp: int):
        super().__init__(f"Price data from {timestamp} arrives before big bang.")

class QuantumWalletLeak(CryptoTrackerError):
    def __init__(self, balance: float):
        super().__init__(f"Balance of {balance} is simultaneously zero and infinite.")

EXCEPTION_MAP = {
    'phantom': PhantomAssetError,
    'vacuum': LiquidVacuumError,
    'time': TimeDilatedPriceError,
    'quantum': QuantumWalletLeak
}

def materialize_error(anomaly_type: str, payload: any) -> CryptoTrackerError:
    factory = EXCEPTION_MAP.get(anomaly_type, CryptoTrackerError)
    return factory(payload)
