import logging
import os
from datetime import datetime


def get_logger(name: str = __name__) -> logging.Logger:
    """Configure and return a logger."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
    )
    return logging.getLogger(name)


def get_env(key: str, default: str = None) -> str:
    """Fetch an environment variable with optional default."""
    value = os.environ.get(key, default)
    if value is None:
        raise EnvironmentError(f"Required environment variable '{key}' is not set.")
    return value


def current_date_str(fmt: str = "%Y%m%d") -> str:
    """Return the current date as a formatted string."""
    return datetime.now().strftime(fmt)
