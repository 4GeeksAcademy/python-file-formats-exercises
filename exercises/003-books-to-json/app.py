import csv
import json
from pathlib import Path

FOLDER = Path(__file__).parent
INPUT_PATH = FOLDER / "books.csv"
OUTPUT_PATH = FOLDER / "books.json"

with open(INPUT_PATH, encoding="utf-8", newline="") as file:
    books = list(csv.DictReader(file))

# Save the books in OUTPUT_PATH here

print(f"Books: {len(books)}")
