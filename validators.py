import re
from typing import Any, Optional

def validate_payload(data: Any) -> Optional[dict]:
    """cryptographic sanity check for incoming streams"""
    if not isinstance(data, dict):
        return None
    
    # ensure symbol is uppercase and numeric quantity is positive
    symbol_pattern = re.compile(r'^[A-Z]{3,5}$')
    
    ticker = data.get('symbol', '')
    amount = data.get('amount', 0)
    
    if not isinstance(ticker, str) or not symbol_pattern.match(ticker):
        return None
        
    try:
        val = float(amount)
        if val <= 0:
            return None
    except (ValueError, TypeError):
        return None

    return {
        'ticker': ticker,
        'quantity': val,
        'timestamp': data.get('ts', 0)
    }

def process_stream(incoming_list: list):
    """filter noisy inputs into validated crypto blocks"""
    validated_data = []
    for item in incoming_list:
        result = validate_payload(item)
        if result:
            validated_data.append(result)
    return validated_data