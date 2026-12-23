# `006` Orders with Lines

In a CSV, everything has to fit in rows. That's why an order with three products takes up three rows, and the customer is repeated in all of them:

```text
order,customer,product,quantity
A-10,Ana,Notebook,2
A-10,Ana,Pen,5
```

JSON can have lists inside, so each order can appear **only once**, with its products inside.

## 📝 Instructions:

1. Open `order_lines.csv`. The rows of the same order aren't always together.

2. Create a list of orders. Each order is a dictionary with `order`, `customer` and `lines`.

3. `lines` is a list of dictionaries with `product` and `quantity`, which is a whole number.

4. Save the list in `orders.json`. The orders go in the order in which they appear for the first time, and so do their products.

## 📎 Expected result:

The beginning of `orders.json`:

```json
[
  {
    "order": "A-10",
    "customer": "Ana",
    "lines": [
      {
        "product": "Notebook",
        "quantity": 2
      },
```

## 💡 Hints:

+ Use a dictionary while you group: the key is the order number and the value is the complete order.

+ If the order isn't in the dictionary yet, add it with `"lines": []`. After that, always add the product with `append`.

+ `list(orders.values())` gives you the list to save.
