from src.config import ConfigManager
from src.loader import DataLoader
from src.writer import DataWriter
from src.database import DatabaseConnector


def main():
    """
    Main application entry point.
    """

    print("=" * 50)
    print("SPRINT 1 DEMO")
    print("=" * 50)

    # Configuration

    config = ConfigManager.from_file(
        "config.json"
    )

    print("\nConfiguration Loaded")

    print(
        "Database:",
        config.get_value(
            "database_path"
        )
    )

    # Data Loading

    print("\nLoading Sample Files")

    csv_loader = DataLoader(
        "sample_data/sample.csv"
    )

    csv_data = csv_loader.load_file()

    print("\nCSV Data")
    print(csv_data)

    json_loader = DataLoader(
        "sample_data/sample.json"
    )

    json_data = json_loader.load_file()

    print("\nJSON Data")
    print(json_data)

    txt_loader = DataLoader(
        "sample_data/sample.txt"
    )

    txt_data = txt_loader.load_file()

    print("\nTXT Data")
    print(txt_data)

    # Data Writing

    print("\nWriting Output Files")

    writer = DataWriter(
        "outputs/final_output.json"
    )

    writer.save_json(
        {
            "status": "success",
            "module": "DataWriter"
        }
    )

    print("Output file created")

    # Database Operations

    print("\nDatabase Operations")

    db = DatabaseConnector(
        config.get_value(
            "database_path"
        )
    )

    db.connect()

    db.execute(
        """
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY,
            name TEXT
        )
        """
    )

    rows = db.fetch_all(
        """
        SELECT name
        FROM sqlite_master
        WHERE type='table'
        """
    )

    print(rows)

    db.close()

    print("\nSprint 1 Demo Completed")


if __name__ == "__main__":
    main()