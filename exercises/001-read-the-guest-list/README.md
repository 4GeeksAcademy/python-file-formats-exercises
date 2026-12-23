# `001` Read the Guest List

A friend sent you the guests of a party in `guests.txt`, with one name on each line. Some lines are empty, and some names have extra spaces.

This is how you open a file and go through its lines:

```py
with open(path, encoding="utf-8") as file:
    for line in file:
        print(line)
```

`with` closes the file when its lines finish, even if something fails. `encoding="utf-8"` reads the accents correctly on any computer.

`GUESTS_PATH` is already prepared in `app.py`: `Path(__file__).parent` is the folder where `app.py` is. With it, the program finds the file no matter where you run it from.

## 📝 Instructions:

1. Open `guests.txt` to see the data.

2. Complete `read_guests(path)`. It returns a list with the names, without the empty lines and without spaces at the beginning or the end.

3. Don't change `guests.txt`.

## 📎 Expected result:

```text
['Ana Torres', 'José Núñez', 'Mei Lin', 'Omar Diaz']
```

## 💡 Hints:

+ Each line ends with an invisible line break. `line.strip()` removes it, and the extra spaces too.

+ An empty text counts as `False` in an `if`.
