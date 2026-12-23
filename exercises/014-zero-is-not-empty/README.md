# `014` Zero Is Not Empty

Three stores send their data. One has **0** bicycles left. Another didn't answer, so its cell is **empty**. They aren't the same: with 0 you know there are none, and with an empty cell you don't know.

The program loses that difference. It has another problem too: it converts the postal code `08001` into the number `8001`. A postal code looks like a number, but you never add it up. It's a text.

## 📝 Instructions:

1. Click **Run** and look for the two problems in `stores.json`.

2. Fix the program:
   - `postal_code` stays as text, with its zeros at the beginning.
   - `bikes` is a whole number, and `0` is still `0`.
   - If the cell is empty, `bikes` is `None`, which is `null` in the JSON.

## 📎 Expected result:

`stores.json`:

```json
[
  {
    "store": "Barcelona",
    "postal_code": "08001",
    "bikes": 0
  },
  {
    "store": "Madrid",
    "postal_code": "28004",
    "bikes": null
  },
  {
    "store": "Málaga",
    "postal_code": "29012",
    "bikes": 14
  }
]
```

## 💡 Hint:

+ In an `if`, the number `0` counts as `False`, but the text `"0"` counts as `True`. Check the text **before** converting it: `if row["bikes"] == "":`.
