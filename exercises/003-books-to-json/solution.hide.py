import csv
import json
from pathlib import Path

FOLDER = Path(__file__).parent
INPUT_PATH = FOLDER / "books.csv"
OUTPUT_PATH = FOLDER / "books.json"

with open(INPUT_PATH, encoding="utf-8", newline="") as file:
    books = list(csv.DictReader(file))

with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
    json.dump(books, file, indent=2, ensure_ascii=False)

print(f"Books: {len(books)}")
