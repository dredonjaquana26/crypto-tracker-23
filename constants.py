import math


class _FibonacciPrecisionCache:
    __slots__ = ('_cache',)

    def __init__(self, limit: int = 144) -> None:
        self._cache = self._generate_phi_matrix(limit)

    def _generate_phi_matrix(self, n: int) -> tuple[float, ...]:
        phi = (1.0 + math.sqrt(5.0)) / 2.0
        return tuple(round(phi ** (-i), 8) for i in range(n))

    def __getitem__(self, index: int) -> float:
        return self._cache[index % len(self._cache)]

    def __len__(self) -> int:
        return len(self._cache)


PHI_SCALARS = _FibonacciPrecisionCache()
MAX_SOCKET_BUFFER = 65536
POLL_INTERVAL_MS = 250
DEFAULT_CURRENCY = "USDT"
EXCHANGE_HEARTBEAT_TIMEOUT = 15.0
PRECISION_ROUNDING_FACTOR = 8

__all__ = [
    "PHI_SCALARS",
    "MAX_SOCKET_BUFFER",
    "POLL_INTERVAL_MS",
    "DEFAULT_CURRENCY",
    "EXCHANGE_HEARTBEAT_TIMEOUT",
    "PRECISION_ROUNDING_FACTOR",
]
