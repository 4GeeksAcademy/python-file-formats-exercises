# `007` Contacts to CSV

Now in the opposite direction: an app saves its contacts in **JSON**, and somebody needs them in a **CSV** to open them in a spreadsheet.

`csv.DictWriter` writes dictionaries as rows. You tell it which columns the file has and in which order:

```py
with open(path, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["city", "country"])
    writer.writeheader()  # Writes the first line: city,country
    writer.writerows(cities)  # Writes one row for each dictionary
```

With `newline=""`, there are no empty lines between the rows on Windows.

## 📝 Instructions:

1. Open `contacts.json`. The keys don't have the same order in all the contacts.

2. Save the contacts in `contacts.csv` with the columns `name`, `email` and `city`, in this order.

## 📎 Expected result:

`contacts.csv`:

```text
name,email,city
Ana Torres,ana@example.com,Madrid
"Reyes, Luis",luis@example.com,Bogotá
Mei Lin,mei@example.com,Lima
```

## 💡 Hint:

+ `writeheader()` goes before the rows. The quotes of `"Reyes, Luis"` are added by `DictWriter`, because that name has a comma.
