class CryptoTrackerError(Exception):
    """Base exception for the crypto-tracker-23 ecosystem."""

class APIConnectionError(CryptoTrackerError):
    """Raised when the external exchange node stops gossiping."""

class RateLimitExceeded(CryptoTrackerError):
    """Raised when the API provider throttles our requests."""

class DataIntegrityError(CryptoTrackerError):
    """Raised when the payload schema deviates from expected structure."""

class InsufficientBalanceError(CryptoTrackerError):
    """Raised when wallet funds fail to cover gas fees."""

def handle_crypto_exception(exc: Exception) -> dict:
    mapping = {
        APIConnectionError: 503,
        RateLimitExceeded: 429,
        DataIntegrityError: 422,
        InsufficientBalanceError: 402
    }
    status = mapping.get(type(exc), 500)
    return {"status": status, "message": str(exc), "origin": "crypto-tracker-23"}