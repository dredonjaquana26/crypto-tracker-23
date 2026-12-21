import time
from typing import Iterable, Dict, Any

class DataSanityError(Exception):
    """Custom exception for crypto data weirdness."""
    pass

def validate_payload(data: Dict[str, Any]) -> Dict[str, Any]:
    """Unusually strict structural check for incoming ticks."""
    required = {"symbol", "price", "volume\