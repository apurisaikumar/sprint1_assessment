from src.loader import (
    DataLoader
)


def test_txt_loader():

    loader = DataLoader(
        "sample_data/sample.txt"
    )

    data = loader.load_file()

    assert isinstance(
        data,
        str
    )