import csv
import json
from pathlib import Path

FOLDER = Path(__file__).parent
INPUT_PATH = FOLDER / "contacts.json"
OUTPUT_PATH = FOLDER / "contacts.csv"

with open(INPUT_PATH, encoding="utf-8") as file:
    contacts = json.load(file)

# Save the contacts in OUTPUT_PATH here
