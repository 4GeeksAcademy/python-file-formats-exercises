# `002` Write the Packing List

You have the things for a trip in a Python list, and you want them in a text file to print it.

To write, open the file with `"w"`:

```py
with open(path, "w", encoding="utf-8") as file:
    file.write("First line\n")
```

`"w"` creates the file. If it already exists, it **deletes what it had** and starts again. `write` doesn't change the line for you: you have to write `\n` at the end.

## 📝 Instructions:

1. Complete `save_packing_list(items, path)`. It writes one line for each thing, with `- ` before it.

2. Click **Run**. The file `packing.txt` appears next to `app.py`.

3. Run it again. The file must have the same three lines, not six.

## 📎 Expected result:

`packing.txt`:

```text
- Passport
- Phone charger
- Sun cream
```

## 💡 Hint:

+ The loop goes **inside** the `with`, so the file is still open.
