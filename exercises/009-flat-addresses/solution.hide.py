import csv
import json
from pathlib import Path

FOLDER = Path(__file__).parent
INPUT_PATH = FOLDER / "customers.json"
OUTPUT_PATH = FOLDER / "customers.csv"

with open(INPUT_PATH, encoding="utf-8") as file:
    customers = json.load(file)

rows = []
for customer in customers:
    address = customer.get("address", {})
    row = {
        "name": customer["name"],
        "street": address.get("street", ""),
        "city": address.get("city", ""),
    }
    rows.append(row)

with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "street", "city"])
    writer.writeheader()
    writer.writerows(rows)
