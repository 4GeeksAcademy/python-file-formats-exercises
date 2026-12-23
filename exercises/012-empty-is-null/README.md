# `012` Empty Is Null

A plant shop keeps its plants in `plants.csv`. Some heights and dates are missing, because nobody wrote them down:

```text
name,height_cm,last_watered
Cactus,,2026-03-15
```

A CSV file only has text, so an empty cell arrives as `""`. But an empty text and a value that **we don't know** are not the same. JSON has a word for the second one: `null`. In Python, it is `None`.

## 📝 Instructions:

1. Click **Run** and open `plants.json`. The empty cells are `""` and the heights are text.

2. Complete `clean_plant(row)`. It receives a row and returns a **new** dictionary with the same keys:
   - An empty `height_cm` or `last_watered` becomes `None`.
   - A `height_cm` with a value becomes a whole number.

3. Run the program again and look at the new `plants.json`.

## 📎 Example:

```py
clean_plant({"name": "Cactus", "height_cm": "", "last_watered": "2026-03-15"})
# {'name': 'Cactus', 'height_cm': None, 'last_watered': '2026-03-15'}
```

In `plants.json` you will see `"height_cm": null`.

## 💡 Hints:

+ `int("")` stops the program with an error. Check if the text is empty before you convert it.

+ `json.dump` writes `None` as `null`. You don't have to do anything else.

+ Don't use `0` for a height you don't know: a plant can't be 0 cm tall.
