# `005` Products by Code

A store looks for its products by their code all day. With a list, it has to go through all of them each time. With a dictionary, it asks for `products["K-02"]` and has the answer.

## 📝 Instructions:

1. Open `products.csv` to see the data. The codes are never repeated.

2. Create a dictionary where each key is a **code**, and each value is another dictionary with the `name` and the `price` of the product. The price is a number with decimals.

3. Save the dictionary in `products.json`.

## 📎 Expected result:

The beginning of `products.json`:

```json
{
  "K-01": {
    "name": "Frying pan",
    "price": 24.9
  },
```

## 💡 Hints:

+ Start with an empty dictionary and add one product in each turn of the loop.

+ `json.dump` saves dictionaries in the same way as lists.
