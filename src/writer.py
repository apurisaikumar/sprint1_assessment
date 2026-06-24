"""
Data writing module.
"""

import json
import pickle
from pathlib import Path
from typing import Any

import pandas as pd

from src.logger import LoggerManager
from src.utils import execution_timer


class BaseFileManager:
    """
    Base class for file operations.
    """

    def __init__(self, file_path: str) -> None:
        self._file_path = file_path

    @property
    def file_path(self) -> str:
        """
        Return file path.
        """
        return self._file_path

    @staticmethod
    def create_directory(file_path: str) -> None:
        """
        Create parent directory if it does not exist.
        """
        Path(file_path).parent.mkdir(
            parents=True,
            exist_ok=True
        )


class DataWriter(BaseFileManager):
    """
    Data writing utility.
    """

    def __init__(
        self,
        file_path: str
    ) -> None:

        super().__init__(file_path)

        self.logger = (
            LoggerManager.get_logger()
        )

    @execution_timer
    def save_csv(
        self,
        data: pd.DataFrame
    ) -> None:
        """
        Save DataFrame as CSV.
        """

        self.create_directory(
            self.file_path
        )

        data.to_csv(
            self.file_path,
            index=False
        )

        self.logger.info(
            "CSV saved: %s",
            self.file_path
        )

    @execution_timer
    def save_json(
        self,
        data: dict[str, Any]
    ) -> None:
        """
        Save dictionary as JSON.
        """

        self.create_directory(
            self.file_path
        )

        with open(
            self.file_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4
            )

        self.logger.info(
            "JSON saved: %s",
            self.file_path
        )

    @execution_timer
    def save_txt(
        self,
        data: str
    ) -> None:
        """
        Save string as TXT.
        """

        self.create_directory(
            self.file_path
        )

        with open(
            self.file_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(data)

        self.logger.info(
            "TXT saved: %s",
            self.file_path
        )

    @execution_timer
    def save_pickle(
        self,
        data: Any
    ) -> None:
        """
        Save object as Pickle.
        """

        self.create_directory(
            self.file_path
        )

        with open(
            self.file_path,
            "wb"
        ) as file:

            pickle.dump(
                data,
                file
            )

        self.logger.info(
            "Pickle saved: %s",
            self.file_path
        )