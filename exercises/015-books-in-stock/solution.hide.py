import csv
from pathlib import Path

FOLDER = Path(__file__).parent
INPUT_PATH = FOLDER / "inventory.csv"
OUTPUT_PATH = FOLDER / "available.csv"

with open(INPUT_PATH, encoding="utf-8", newline="") as file:
    books = list(csv.DictReader(file))

available = []
for book in books:
    if int(book["stock"]) > 0:
        available.append({"title": book["title"], "author": book["author"], "price": book["price"]})

with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["title", "author", "price"])
    writer.writeheader()
    writer.writerows(available)
