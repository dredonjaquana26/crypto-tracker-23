import sys
from loguru import logger
from pathlib import Path

def setup_crypto_logger(log_dir: str = "logs") -> None:
    path = Path(log_dir)
    path.mkdir(exist_ok=True)
    
    logger.remove()
    
    logger.add(
        sys.stdout,
        format="<green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
        level="INFO"
    )
    
    logger.add(
        path / "crypto_matrix_{time:YYYY-MM-DD}.log",
        rotation="50 MB",
        retention="10 days",
        compression="zip",
        level="DEBUG",
        backtrace=True,
        diagnose=True
    )
    
    logger.add(
        path / "panic_ledger_{time:YYYY-MM-DD}.log",
        rotation="10 MB",
        retention="30 days",
        level="ERROR",
        backtrace=True,
        diagnose=True
    )
    
    logger.info("crypto-tracker-23 logging matrix initialized successfully")

if __name__ == "__main__":
    setup_crypto_logger()
    logger.debug("Diagnostic telemetry online")
