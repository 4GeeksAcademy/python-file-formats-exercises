from pathlib import Path

OUTPUT_PATH = Path(__file__).parent / "packing.txt"


def save_packing_list(items, path):
    with open(path, "w", encoding="utf-8") as file:
        for item in items:
            file.write(f"- {item}\n")


save_packing_list(["Passport", "Phone charger", "Sun cream"], OUTPUT_PATH)
