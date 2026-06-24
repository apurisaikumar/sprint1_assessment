"""
Utility functions for the Sprint 1 project.
"""

import os
import time
from datetime import datetime
from functools import wraps
from typing import Callable

from src.exceptions import InvalidFileException
from src.logger import LoggerManager


def execution_timer(func: Callable) -> Callable:
    """
    Decorator to measure function execution time.
    """

    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()

        result = func(*args, **kwargs)

        end_time = time.time()

        logger = LoggerManager.get_logger()
        logger.info(
            f"{func.__name__} executed in "
            f"{end_time - start_time:.4f} seconds"
        )

        return result

    return wrapper


def validate_path(file_path: str) -> bool:
    """
    Validate whether a file path exists.
    """

    if not os.path.exists(file_path):
        raise InvalidFileException(
            f"File path does not exist: {file_path}"
        )

    return True


def generate_timestamp() -> str:
    """
    Generate current timestamp.
    """

    return datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )


def get_logger():
    """
    Return application logger.
    """

    return LoggerManager.get_logger()