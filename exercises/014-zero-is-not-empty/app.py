import csv
import json
from pathlib import Path

FOLDER = Path(__file__).parent
INPUT_PATH = FOLDER / "stores.csv"
OUTPUT_PATH = FOLDER / "stores.json"

with open(INPUT_PATH, encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))

stores = []
for row in rows:
    bikes = 0
    if row["bikes"]:
        bikes = int(row["bikes"])
    if not bikes:
        bikes = None
    stores.append({"store": row["store"], "postal_code": int(row["postal_code"]), "bikes": bikes})

with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
    json.dump(stores, file, indent=2, ensure_ascii=False)
