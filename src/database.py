import sqlite3
from typing import Any

from src.exceptions import DatabaseConnectionException
from src.logger import LoggerManager


class DatabaseConnector:
    """
    SQLite database connector.
    """

    def __init__(
        self,
        database_path: str
    ) -> None:

        self._database_path = database_path
        self._connection = None

        self.logger = (
            LoggerManager.get_logger()
        )

    @property
    def database_path(self) -> str:
        """
        Return database path.
        """
        return self._database_path

    def connect(self) -> None:
        """
        Create database connection.
        """

        try:

            self._connection = sqlite3.connect(
                self.database_path
            )

            self.logger.info(
                "Connected to database: %s",
                self.database_path
            )

        except sqlite3.Error as error:

            raise DatabaseConnectionException(
                str(error)
            )

    def execute(
        self,
        query: str,
        params: tuple = ()
    ) -> None:
        """
        Execute SQL query.
        """

        cursor = self._connection.cursor()

        cursor.execute(
            query,
            params
        )

        self._connection.commit()

        self.logger.info(
            "Query executed successfully"
        )

    def fetch_all(
        self,
        query: str
    ) -> list[Any]:
        """
        Fetch query results.
        """

        cursor = self._connection.cursor()

        cursor.execute(query)

        return cursor.fetchall()

    def close(self) -> None:
        """
        Close database connection.
        """

        if self._connection:

            self._connection.close()

            self.logger.info(
                "Database connection closed"
            )
