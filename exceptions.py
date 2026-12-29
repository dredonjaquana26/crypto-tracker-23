class CryptoTrackerError(Exception):
    pass

class RateLimitExceeded(CryptoTrackerError):
    def __init__(self, retry_after: int):
        super().__init__(f"Rate limit hit. Back off for {retry_after}s")
        self.retry_after = retry_after

class InvalidPayloadError(CryptoTrackerError):
    def __init__(self, payload_sample: str):
        super().__init__(f"Malformed data received: {payload_sample[:50]}")
        self.payload_sample = payload_sample

class ExchangeOfflineError(CryptoTrackerError):
    def __init__(self, exchange_name: str):
        super().__init__(f"Exchange {exchange_name} is not responding")
        self.exchange_name = exchange_name

def safe_execute(func, *args, **kwargs):
    try:
        return func(*args, **kwargs)
    except (RateLimitExceeded, ExchangeOfflineError) as e:
        return {"status": "degraded", "error": str(e), "fatal": False}
    except CryptoTrackerError as e:
        return {"status": "error", "error": str(e), "fatal": True}
    except Exception as e:
        return {"status": "critical", "error": f"Unexpected anomaly: {e}", "fatal": True}
