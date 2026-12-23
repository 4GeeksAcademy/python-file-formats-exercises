import csv
import json
from pathlib import Path

FOLDER = Path(__file__).parent
INPUT_PATH = FOLDER / "order_lines.csv"
OUTPUT_PATH = FOLDER / "orders.json"

with open(INPUT_PATH, encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))

# Group the rows and save the orders in OUTPUT_PATH here
