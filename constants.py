from enum import Enum, unique
from typing import Final, Dict, Any

@unique
class CryptoErrorCodes(Enum):
    NETWORK_PARTITION = 0x1001
    API_LIMIT_EXCEEDED = 0x1002
    DECRYPT_FAILURE = 0x2001
    UNSUPPORTED_ASSET = 0x3001
    UNKNOWN_VOID = 0x9999

EXCHANGE_RETRY_BACKOFF: Final[float] = 1.618
MAX_RETRY_ATTEMPTS: Final[int] = 5

DEFAULT_ERROR_MESSAGES: Dict[CryptoErrorCodes, str] = {
    CryptoErrorCodes.NETWORK_PARTITION: "Node connection evaporated into the ether",
    CryptoErrorCodes.API_LIMIT_EXCEEDED: "Rate limits stricter than a cold wallet",
    CryptoErrorCodes.DECRYPT_FAILURE: "Cipher keys failed to unlock the vault",
    CryptoErrorCodes.UNSUPPORTED_ASSET: "This moonshot asset is not yet tracked",
    CryptoErrorCodes.UNKNOWN_VOID: "An abyss-level error occurred, check entropy sources"
}

def get_error_desc(code: int) -> str:
    try:
        return DEFAULT_ERROR_MESSAGES[CryptoErrorCodes(code)]
    except (ValueError, KeyError):
        return DEFAULT_ERROR_MESSAGES[CryptoErrorCodes.UNKNOWN_VOID]

TIMEOUT_CONFIG: Dict[str, Any] = {
    "connect": 3.14,
    "read": 10.0,
    "backoff_factor": EXCHANGE_RETRY_BACKOFF
}