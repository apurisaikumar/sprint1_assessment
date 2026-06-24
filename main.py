from src.exceptions import InvalidFileException


def validate_file(file_path: str) -> None:
    """
    Validate the provided file path.
    """
    if not file_path:
        raise InvalidFileException("File path cannot be empty")


try:
    validate_file("")
except InvalidFileException as error:
    print(f"Error: {error}")
finally:
    print("Validation completed.")