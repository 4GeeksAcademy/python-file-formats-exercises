import csv
import json
from pathlib import Path

FOLDER = Path(__file__).parent
INPUT_PATH = FOLDER / "answers.csv"
OUTPUT_PATH = FOLDER / "answers.json"

with open(INPUT_PATH, encoding="utf-8", newline="") as file:
    answers = list(csv.DictReader(file))

for answer in answers:
    answer["dinner"] = answer["dinner"].lower() == "yes"

with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
    json.dump(answers, file, indent=2, ensure_ascii=False)
