import pandas as pd

from src.writer import DataWriter

# CSV Test

csv_data = pd.DataFrame(
    {
        "id": [1, 2],
        "name": [
            "Saikumar",
            "OpenAI"
        ]
    }
)

csv_writer = DataWriter(
    "outputs/output.csv"
)

csv_writer.save_csv(
    csv_data
)

# JSON Test

json_writer = DataWriter(
    "outputs/output.json"
)

json_writer.save_json(
    {
        "name": "Saikumar",
        "role": "AI/ML Engineer"
    }
)

# TXT Test

txt_writer = DataWriter(
    "outputs/output.txt"
)

txt_writer.save_txt(
    "Sprint 1 completed successfully"
)

# Pickle Test

pickle_writer = DataWriter(
    "outputs/output.pkl"
)

pickle_writer.save_pickle(
    {
        "project": "Sprint 1",
        "status": "Completed"
    }
)

print("All files written successfully.")