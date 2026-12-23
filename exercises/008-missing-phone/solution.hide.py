import csv
import json
from pathlib import Path

FOLDER = Path(__file__).parent
INPUT_PATH = FOLDER / "students.json"
OUTPUT_PATH = FOLDER / "students.csv"

with open(INPUT_PATH, encoding="utf-8") as file:
    students = json.load(file)

rows = []
for student in students:
    row = {
        "name": student["name"],
        "course": student.get("course", ""),
        "phone": student.get("phone", ""),
    }
    rows.append(row)

with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "course", "phone"])
    writer.writeheader()
    writer.writerows(rows)
