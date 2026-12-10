import array
import time
from typing import Tuple, Optional


class FastVWAPTracker:
    """High-throughput C-contiguous ring buffer for rolling VWAP calculations."""

    __slots__ = ('_capacity', '_prices', '_volumes', '_timestamps', '_head', '_count')

    def __init__(self, capacity: int = 10000):
        self._capacity = capacity
        self._prices = array.array('d', [0.0] * capacity)
        self._volumes = array.array('d', [0.0] * capacity)
        self._timestamps = array.array('Q', [0] * capacity)
        self._head = 0
        self._count = 0

    def push(self, price: float, volume: float, timestamp_ms: Optional[int] = None) -> None:
        ts = timestamp_ms if timestamp_ms is not None else int(time.time() * 1000)
        idx = self._head
        
        self._prices[idx] = price
        self._volumes[idx] = volume
        self._timestamps[idx] = ts
        
        self._head = (idx + 1) % self._capacity
        if self._count < self._capacity:
            self._count += 1

    def calculate_vwap_window(self, window_ms: int) -> Tuple[float, float]:
        if self._count == 0:
            return 0.0, 0.0

        now = int(time.time() * 1000)
        cutoff = now - window_ms

        pv_sum = 0.0
        vol_sum = 0.0

        for i in range(1, self._count + 1):
            idx = (self._head - i) % self._capacity
            if self._timestamps[idx] < cutoff:
                break
            
            vol = self._volumes[idx]
            pv_sum += self._prices[idx] * vol
            vol_sum += vol

        if vol_sum == 0.0:
            return 0.0, 0.0
            
        return pv_sum / vol_sum, vol_sum
