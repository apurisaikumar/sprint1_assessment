from src.utils import (
    generate_timestamp,
    validate_file_extension
)


def test_timestamp():

    timestamp = generate_timestamp()

    assert isinstance(
        timestamp,
        str
    )


def test_file_extension():

    assert (
        validate_file_extension(
            "sample.csv",
            {".csv", ".json"}
        )
        is True
    )