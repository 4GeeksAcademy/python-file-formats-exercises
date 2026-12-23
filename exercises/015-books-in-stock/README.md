# `015` Books in Stock

A bookstore wants to send its customers a CSV with the books they can buy today. The complete file also has data that customers shouldn't see, such as the cost of each book.

You have to choose the **rows** (only some books) and the **columns** (only some data).

## 📝 Instructions:

1. Open `inventory.csv` to see the data.

2. Create `available.csv` with only the books that have at least one unit in `stock`.

3. The new file has only the columns `title`, `author` and `price`, in this order.

4. Don't change `inventory.csv`.

## 📎 Expected result:

`available.csv`:

```text
title,author,price
The Quiet Harbor,Nora Vidal,14.50
"Salt, Bread and Rain",Iván Peña,9.90
Night Trains,Oda Berg,21.00
```

## 💡 Hints:

+ `"0"` is a text. Convert it with `int()` before you compare it.

+ Create a new dictionary with the three columns. If you give `DictWriter` a dictionary with more keys, it stops with an error.

+ The price can stay as text: you only copy it.
