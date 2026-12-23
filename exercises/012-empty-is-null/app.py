import csv
import json
from pathlib import Path

FOLDER = Path(__file__).parent


def clean_plant(row):
    # Your code here
    return row


with open(FOLDER / "plants.csv", encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))

plants = [clean_plant(row) for row in rows]

with open(FOLDER / "plants.json", "w", encoding="utf-8") as file:
    json.dump(plants, file, indent=2, ensure_ascii=False)

print(f"Plants: {len(plants)}")
