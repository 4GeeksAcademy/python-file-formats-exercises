import csv
import json
from pathlib import Path

FOLDER = Path(__file__).parent
INPUT_PATH = FOLDER / "customers.json"
OUTPUT_PATH = FOLDER / "customers.csv"

# Read the customers, create the rows and save them in OUTPUT_PATH here
