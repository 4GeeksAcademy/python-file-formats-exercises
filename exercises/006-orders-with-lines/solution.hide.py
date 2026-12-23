import csv
import json
from pathlib import Path

FOLDER = Path(__file__).parent
INPUT_PATH = FOLDER / "order_lines.csv"
OUTPUT_PATH = FOLDER / "orders.json"

with open(INPUT_PATH, encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))

orders = {}
for row in rows:
    number = row["order"]
    if number not in orders:
        orders[number] = {"order": number, "customer": row["customer"], "lines": []}
    line = {"product": row["product"], "quantity": int(row["quantity"])}
    orders[number]["lines"].append(line)

with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
    json.dump(list(orders.values()), file, indent=2, ensure_ascii=False)
