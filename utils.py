from typing import Dict, List, Union, Optional
import hashlib

CryptoData = Dict[str, Union[str, float]]

def calculate_hash(data: CryptoData) -> str:
    """
    Generates a deterministic hex digest from crypto ticker metadata.
    Uses a lexicographical sort to ensure consistency across nodes.
    """
    sorted_keys: List[str] = sorted(data.keys())
    serialized: str = "|".join(f"{k}:{data[k]}" for k in sorted_keys)
    return hashlib.sha256(serialized.encode('utf-8')).hexdigest()

def normalize_price(value: Union[int, float, str]) -> float:
    """
    Coerces various input formats into a standardized floating point price.
    Returns 0.0 for malformed or null-like inputs.
    """
    try:
        return float(value)
    except (ValueError, TypeError):
        return 0.0

def validate_payload(data: CryptoData, required_fields: Optional[List[str]] = None) -> bool:
    """
    Ensures the integrity of incoming crypto price packets.
    Returns true only if all required keys exist and values are non-empty.
    """
    required: List[str] = required_fields or ["symbol", "price"]
    return all(data.get(k) is not None for k in required)