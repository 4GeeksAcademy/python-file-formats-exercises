# `013` Yes and No

A form saves `yes` or `no` in a CSV, but the JSON should have `true` or `false`, without quotes.

This program uses `bool()` to convert the answers, and the result is wrong: everybody is coming to dinner. `bool` doesn't read the text. It only checks whether it is empty, so `bool("no")` is `True`.

## 📝 Instructions:

1. Click **Run** and compare `answers.json` with `answers.csv`.

2. Fix the program: `yes` is `True` and `no` is `False`. Some people wrote it in uppercase.

## 📎 Expected result:

The beginning of `answers.json`:

```json
[
  {
    "name": "Ana",
    "dinner": true
  },
  {
    "name": "Luis",
    "dinner": false
  },
```

## 💡 Hints:

+ A comparison with `==` already gives you `True` or `False`.

+ `"YES".lower()` gives you `"yes"`.

+ Python writes `True`, and JSON writes `true`. `json.dump` changes it for you.
