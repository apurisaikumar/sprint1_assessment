from src.loader import DataLoader

print("\nCSV DATA")
print("-" * 40)

csv_loader = DataLoader(
    "sample_data/sample.csv"
)

print(
    csv_loader.load_file()
)

print("\nJSON DATA")
print("-" * 40)

json_loader = DataLoader(
    "sample_data/sample.json"
)

print(
    json_loader.load_file()
)

print("\nTXT DATA")
print("-" * 40)

txt_loader = DataLoader(
    "sample_data/sample.txt"
)

print(
    txt_loader.load_file()
)