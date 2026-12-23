import csv
import json
from pathlib import Path

FOLDER = Path(__file__).parent


def clean_plant(row):
    height = None
    if row["height_cm"] != "":
        height = int(row["height_cm"])
    last_watered = None
    if row["last_watered"] != "":
        last_watered = row["last_watered"]
    return {"name": row["name"], "height_cm": height, "last_watered": last_watered}


with open(FOLDER / "plants.csv", encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))

plants = [clean_plant(row) for row in rows]

with open(FOLDER / "plants.json", "w", encoding="utf-8") as file:
    json.dump(plants, file, indent=2, ensure_ascii=False)

print(f"Plants: {len(plants)}")
