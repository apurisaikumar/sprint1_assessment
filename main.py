from src.config import ConfigManager

config = ConfigManager.from_file(
    "config.json"
)

print(
    "Database:",
    config.get_value(
        "database_path"
    )
)

print(
    "Log Level:",
    config.get_value(
        "log_level"
    )
)

print(
    "Output Directory:",
    config.get_value(
        "output_directory"
    )
)