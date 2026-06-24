import json
import logging
import os
import sqlite3
import time
from datetime import datetime
from functools import wraps
from typing import Any, Callable

from src.exceptions import InvalidFileException
from src.logger import LoggerManager


def execution_timer(func: Callable) -> Callable:
    """
    Decorator to measure function execution time.

    Args:
        func (Callable): Function to be wrapped.

    Returns:
        Callable: Wrapped function.
    """

    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()

        try:
            result = func(*args, **kwargs)
            return result

        finally:
            end_time = time.time()

            logger = LoggerManager.get_logger()

            logger.info(
                "%s executed in %.4f seconds",
                func.__name__,
                end_time - start_time
            )

    return wrapper


def validate_path(file_path: str) -> bool:
    """
    Validate whether the provided path exists.

    Args:
        file_path (str): Path to validate.

    Returns:
        bool: True if path exists.

    Raises:
        InvalidFileException: If path does not exist.
    """

    if not os.path.exists(file_path):
        raise InvalidFileException(
            f"File path does not exist: {file_path}"
        )

    return True


def validate_file_extension(
    file_path: str,
    supported_extensions: set[str]
) -> bool:
    """
    Validate file extension.

    Args:
        file_path (str): File path.
        supported_extensions (set[str]): Supported extensions.

    Returns:
        bool: True if extension is valid.

    Raises:
        InvalidFileException: If extension is unsupported.
    """

    extension = os.path.splitext(file_path)[1].lower()

    if extension not in supported_extensions:
        raise InvalidFileException(
            f"Unsupported file format: {extension}"
        )

    return True


def generate_timestamp() -> str:
    """
    Generate current timestamp.

    Returns:
        str: Current timestamp string.
    """

    return datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )


def read_json_config(
    config_path: str
) -> dict[str, Any]:
    """
    Read JSON configuration file.

    Args:
        config_path (str): Configuration file path.

    Returns:
        dict[str, Any]: Configuration data.

    Raises:
        InvalidFileException: If file path is invalid.
        json.JSONDecodeError: If JSON is invalid.
    """

    validate_path(config_path)

    with open(
        config_path,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def get_logger() -> logging.Logger:
    """
    Return application logger.

    Returns:
        logging.Logger: Configured logger instance.
    """

    return LoggerManager.get_logger()


def create_db_connection(
    db_path: str
) -> sqlite3.Connection:
    """
    Create SQLite database connection.

    Args:
        db_path (str): Database file path.

    Returns:
        sqlite3.Connection: Database connection object.
    """

    return sqlite3.connect(db_path)

