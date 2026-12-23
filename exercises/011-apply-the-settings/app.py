import csv
import json
from pathlib import Path

import yaml

FOLDER = Path(__file__).parent
TICKETS_PATH = FOLDER / "tickets.csv"
SETTINGS_PATH = FOLDER / "settings.yaml"
OUTPUT_PATH = FOLDER / "final_prices.json"

# Read the two files, calculate the prices and save them in OUTPUT_PATH here
