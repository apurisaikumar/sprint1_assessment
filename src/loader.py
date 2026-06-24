"""
Data loading module.
"""

import json
from pathlib import Path
from typing import Any

import pandas as pd

from src.exceptions import (
    InvalidFileException,
    UnsupportedFileFormatException
)

from src.logger import LoggerManager

from src.utils import (
    execution_timer,
    validate_path
)


class BaseFileManager:
    """
    Base class for file operations.
    """

    def __init__(
        self,
        file_path: str
    ) -> None:

        self._file_path = file_path

    @property
    def file_path(self) -> str:
        """
        Return file path.
        """

        return self._file_path

    @staticmethod
    def get_extension(
        file_path: str
    ) -> str:
        """
        Return file extension.
        """

        return Path(
            file_path
        ).suffix.lower()


class DataLoader(
    BaseFileManager
):
    """
    Data loading utility.
    """

    SUPPORTED_FORMATS = {
        ".csv",
        ".json",
        ".txt"
    }

    def __init__(
        self,
        file_path: str
    ) -> None:

        super().__init__(file_path)

        self.logger = (
            LoggerManager.get_logger()
        )

    @execution_timer
    def load_csv(
        self
    ) -> pd.DataFrame:
        """
        Load CSV file.
        """

        validate_path(
            self.file_path
        )

        self.logger.info(
            "Loading CSV: %s",
            self.file_path
        )

        return pd.read_csv(
            self.file_path
        )

    @execution_timer
    def load_json(
        self
    ) -> dict[str, Any]:
        """
        Load JSON file.
        """

        validate_path(
            self.file_path
        )

        self.logger.info(
            "Loading JSON: %s",
            self.file_path
        )

        with open(
            self.file_path,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(
                file
            )

    @execution_timer
    def load_txt(
        self
    ) -> str:
        """
        Load TXT file.
        """

        validate_path(
            self.file_path
        )

        self.logger.info(
            "Loading TXT: %s",
            self.file_path
        )

        with open(
            self.file_path,
            "r",
            encoding="utf-8"
        ) as file:

            return file.read()

    @execution_timer
    def load_file(
        self
    ) -> Any:
        """
        Load file based on extension.
        """

        extension = (
            self.get_extension(
                self.file_path
            )
        )

        if extension not in (
            self.SUPPORTED_FORMATS
        ):

            raise (
                UnsupportedFileFormatException(
                    f"Unsupported format: {extension}"
                )
            )

        if extension == ".csv":
            return self.load_csv()

        if extension == ".json":
            return self.load_json()

        if extension == ".txt":
            return self.load_txt()

        raise InvalidFileException(
            "Unable to process file."
        )