"""
Logger configuration module.

Provides a centralized logger instance for the application.
"""

import logging
import os


class LoggerManager:
    """
    Singleton-style logger manager.
    """

    _logger = None

    @classmethod
    def get_logger(cls) -> logging.Logger:
        """
        Returns a configured logger instance.
        """
        if cls._logger is None:

            os.makedirs("logs", exist_ok=True)

            logger = logging.getLogger("SprintLogger")
            logger.setLevel(logging.INFO)

            if not logger.handlers:

                formatter = logging.Formatter(
                    "%(asctime)s - %(levelname)s - %(message)s"
                )

                file_handler = logging.FileHandler(
                    "logs/application.log"
                )
                file_handler.setFormatter(formatter)

                console_handler = logging.StreamHandler()
                console_handler.setFormatter(formatter)

                logger.addHandler(file_handler)
                logger.addHandler(console_handler)

            cls._logger = logger

        return cls._logger