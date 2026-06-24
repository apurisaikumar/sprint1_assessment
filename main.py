from src.utils import (
    generate_timestamp,
    validate_path
)

print(generate_timestamp())

try:
    validate_path("sample.csv")
except Exception as error:
    print(error)