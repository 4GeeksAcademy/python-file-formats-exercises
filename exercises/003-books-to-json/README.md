# `003` Books to JSON

A library exported its books to a **CSV** file, `books.csv`. A new website needs the same data in **JSON**.

In a CSV file, the first line has the names of the columns. `csv.DictReader` uses them as keys and gives you one dictionary for each row:

```py
{"title": "The Quiet Harbor", "author": "Nora Vidal", "language": "English"}
```

## 📝 Instructions:

1. Open `books.csv` to see the data, and click **Run**. The program already reads the file.

2. Save the list `books` in a new file called `books.json`, next to `app.py`. The path is ready in `OUTPUT_PATH`.

3. Don't change `books.csv`.

## 📎 Expected result:

The beginning of `books.json`:

```json
[
  {
    "title": "The Quiet Harbor",
    "author": "Nora Vidal",
    "language": "English"
  },
```

## 💡 Hints:

+ Open the new file with `"w"` and `encoding="utf-8"`.

+ `json.dump(data, file, indent=2, ensure_ascii=False)` writes the data in the file. `indent=2` makes it easy to read, and `ensure_ascii=False` keeps the accents as they are.

+ One title has commas inside. `DictReader` knows how to read it, but `line.split(",")` would break it.
