import sys
import time
from typing import Any, Callable, TextIO

class QuantumLogger:
    def __init__(self, stream: TextIO = sys.stdout) -> None:
        self.stream = stream

    def emit(self, level: str, message: str) -> None:
        timestamp: float = time.time()
        formatted: str = f"[CRYPTO-23] <{timestamp:.4f}> ({level.upper()}): {message}\n"
        self.stream.write(formatted)
        self.stream.flush()

    def info(self, message: str) -> None:
        """Log informational messages to the configured stream."""
        self.emit("info", message)

    def panic(self, message: str) -> None:
        """Log critical errors that disrupt the crypto tracking pipeline."""
        self.emit("panic", message)

def warp_log(func: Callable[..., Any]) -> Callable[..., Any]:
    """Decorator to wrap execution with quantum logging traces."""
    logger = QuantumLogger()
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        logger.info(f"Executing {func.__name__} with args={args} kwargs={kwargs}")
        try:
            result: Any = func(*args, **kwargs)
            logger.info(f"{func.__name__} completed successfully")
            return result
        except Exception as exc:
            logger.panic(f"{func.__name__} failed with {exc!r}")
            raise
    return wrapper
