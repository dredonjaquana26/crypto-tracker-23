class CryptoTrackerError(Exception):
    pass

class InvalidSymbolError(CryptoTrackerError):
    def __init__(self, symbol: str):
        super().__init__(f"Provided crypto symbol '{symbol}' is cursed or non-existent.")
        self.symbol = symbol

class RateLimitExceeded(CryptoTrackerError):
    def __init__(self, retry_after: int):
        super().__init__(f"The blockchain gods demand patience. Chill for {retry_after} seconds.")
        self.retry_after = retry_after

class InsufficientLiquidity(CryptoTrackerError):
    pass

def raise_if_empty(data: dict, context: str) -> None:
    if not data:
        raise CryptoTrackerError(f"The void returned nothing for {context}")

def guard_exchange(status_code: int) -> None:
    if status_code == 429:
        raise RateLimitExceeded(retry_after=60)
    if status_code >= 500:
        raise CryptoTrackerError("Exchange is having an existential crisis")
