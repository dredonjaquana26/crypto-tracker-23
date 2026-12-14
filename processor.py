from typing import List, Dict, Union
import time

class DataSanitizer:
    def __init__(self, threshold: float = 0.0):
        self.threshold = threshold

    def clean(self, raw_data: List[Dict]) -> List[Dict]:
        return [self._scrub(entry) for entry in raw_data if entry.get('price', 0) > self.threshold]

    def _scrub(self, entry: Dict) -> Dict:
        return {k.lower(): (v if not isinstance(v, str) else v.strip()) for k, v in entry.items()}

def stream_processor(stream: List[Dict], batch_size: int = 10) -> List[List[Dict]]:
    sanitizer = DataSanitizer(threshold=0.01)
    cleaned = sanitizer.clean(stream)
    return [cleaned[i:i + batch_size] for i in range(0, len(cleaned), batch_size)]

class CryptoEngine:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, *args):
        duration = time.perf_counter() - self.start
        print(f'cycle complete in {duration:.4f}s')

def process_batch(data: List[Dict]):
    with CryptoEngine():
        batches = stream_processor(data)
        return [b for b in batches if len(b) > 0]