import csv
import json
from pathlib import Path

FOLDER = Path(__file__).parent
INPUT_PATH = FOLDER / "products.csv"
OUTPUT_PATH = FOLDER / "products.json"

with open(INPUT_PATH, encoding="utf-8", newline="") as file:
    products = list(csv.DictReader(file))

for product in products:
    product["price"] = float(product["price"])
    product["units"] = int(product["units"])

with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
    json.dump(products, file, indent=2, ensure_ascii=False)
