"""
Custom exception classes.
"""


class InvalidFileException(Exception):
    """Raised when file path is invalid."""
    pass


class UnsupportedFileFormatException(Exception):
    """Raised when file format is unsupported."""
    pass


class DatabaseConnectionException(Exception):
    """Raised when database connection fails."""
    pass


class ConfigurationException(Exception):
    """Raised when configuration is invalid."""
    pass