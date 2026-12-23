from pathlib import Path

GUESTS_PATH = Path(__file__).parent / "guests.txt"


def read_guests(path):
    guests = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            name = line.strip()
            if name:
                guests.append(name)
    return guests


print(read_guests(GUESTS_PATH))
