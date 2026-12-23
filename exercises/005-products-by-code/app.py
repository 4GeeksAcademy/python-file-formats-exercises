import csv
import json
from pathlib import Path

FOLDER = Path(__file__).parent
INPUT_PATH = FOLDER / "products.csv"
OUTPUT_PATH = FOLDER / "products.json"

with open(INPUT_PATH, encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))

# Create the dictionary and save it in OUTPUT_PATH here
