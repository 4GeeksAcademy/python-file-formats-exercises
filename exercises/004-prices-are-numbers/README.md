# `004` Prices Are Numbers

Everything you read from a CSV is **text**, even the numbers. If you save it in a JSON as it is, `"4.50"` keeps its quotes, and another program can't add it up.

## 📝 Instructions:

1. Click **Run** and open `products.json`. The prices and the units are texts.

2. Change the program so that `price` is a number with decimals and `units` is a whole number. `name` is still a text.

## 📎 Expected result:

The beginning of `products.json`:

```json
[
  {
    "name": "Olive oil",
    "price": 8.95,
    "units": 12
  },
```

## 💡 Hints:

+ `float("4.50")` gives you `4.5`, and `int("12")` gives you `12`.

+ Convert the values of each row before you save the list.
