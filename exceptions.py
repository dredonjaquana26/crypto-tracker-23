class CryptoTrackerError(Exception):
    """Base exception for the crypto-tracker-23 ecosystem."""

class APIConnectionFault(CryptoTrackerError):
    """Raised when external data providers go dark."""

class RateLimitExceeded(CryptoTrackerError):
    """Too many requests to exchange endpoints."""

class InvalidPayloadFormat(CryptoTrackerError):
    """Schema validation mismatch for incoming stream."""

class WalletSyncFailure(CryptoTrackerError):
    """Data discrepancy during balance reconciliation."""

def handle_crypto_exception(e: Exception) -> dict:
    """Transform internal errors into readable diagnostics."""
    error_map = {
        APIConnectionFault: "upstream_service_offline",
        RateLimitExceeded: "cooldown_period_active",
        InvalidPayloadFormat: "malformed_data_structure",
        WalletSyncFailure: "ledger_synchronization_anomaly"
    }
    
    code = error_map.get(type(e), "unknown_runtime_anomaly")
    return {
        "status": "error",
        "error_code": code,
        "message": str(e),
        "severity": "critical" if isinstance(e, WalletSyncFailure) else "warning"
    }