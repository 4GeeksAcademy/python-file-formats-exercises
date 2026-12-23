import csv
import json
from pathlib import Path

import yaml

FOLDER = Path(__file__).parent
TICKETS_PATH = FOLDER / "tickets.csv"
SETTINGS_PATH = FOLDER / "settings.yaml"
OUTPUT_PATH = FOLDER / "final_prices.json"

with open(TICKETS_PATH, encoding="utf-8", newline="") as file:
    tickets = list(csv.DictReader(file))

with open(SETTINGS_PATH, encoding="utf-8") as file:
    settings = yaml.safe_load(file)

final_prices = []
for ticket in tickets:
    price = float(ticket["price"])
    if ticket["type"] in settings["discounted_types"]:
        price = price * (100 - settings["discount_percent"]) / 100
    final_prices.append({"name": ticket["name"], "final_price": round(price, 2)})

with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
    json.dump(final_prices, file, indent=2, ensure_ascii=False)
