import csv
import json
from pathlib import Path

FOLDER = Path(__file__).parent
INPUT_PATH = FOLDER / "contacts.json"
OUTPUT_PATH = FOLDER / "contacts.csv"

with open(INPUT_PATH, encoding="utf-8") as file:
    contacts = json.load(file)

with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "email", "city"])
    writer.writeheader()
    writer.writerows(contacts)
