"""
Custom exception classes for the Sprint 1 project.

This module contains all application-specific exceptions used across
the project to improve error handling and debugging.
"""


class InvalidFileException(Exception):
    """
    Raised when the provided file path is invalid.
    """

    pass


class UnsupportedFileFormatException(Exception):
    """
    Raised when the file format is not supported.
    """

    pass


class DatabaseConnectionException(Exception):
    """
    Raised when a database connection cannot be established.
    """

    pass


class ConfigurationException(Exception):
    """
    Raised when configuration data is missing or invalid.
    """

    pass