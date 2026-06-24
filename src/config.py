from src.exceptions import (
    ConfigurationException
)

from src.utils import (
    read_json_config
)


class ConfigManager:
    """
    Application configuration manager.
    """

    def __init__(
        self,
        config_data: dict
    ) -> None:

        self._config_data = (
            config_data
        )

    @property
    def config_data(self) -> dict:
        """
        Return configuration data.
        """

        return self._config_data

    @classmethod
    def from_file(
        cls,
        config_path: str
    ):
        """
        Create ConfigManager
        from JSON file.
        """

        config_data = (
            read_json_config(
                config_path
            )
        )

        return cls(
            config_data
        )

    def get_value(
        self,
        key: str
    ):
        """
        Get configuration value.
        """

        if key not in (
            self._config_data
        ):

            raise (
                ConfigurationException(
                    f"Missing configuration key: {key}"
                )
            )

        return (
            self._config_data[key]
        )

