# `008` Missing Phone

In a JSON, a piece of data can simply not be there. In this one, some students have no `phone` key, and the program stops with an error: `KeyError: 'phone'`.

In a CSV that isn't possible: all the rows have the same columns, so what is missing is an **empty cell**.

## 📝 Instructions:

1. Click **Run** and read the last line of the error. Which student does it fail with?

2. Change the program so the cells without data are empty in `students.csv`. The phone or the course can be missing. The name is always there.

## 📎 Expected result:

`students.csv`:

```text
name,course,phone
Ana,Python,555-0101
Luis,Python,
Eva,,555-0103
```

## 💡 Hint:

+ `student.get("phone", "")` gives you an empty text if there is no phone.
