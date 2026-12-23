# `009` Flat Addresses

A delivery company wants a CSV with the addresses of its customers. The data is in a JSON, and each address is a dictionary **inside** the customer:

```json
{"name": "Ana Torres", "address": {"street": "Sol 4", "city": "Madrid"}}
```

A CSV has no dictionaries inside. You have to **flatten** the data: move what is inside to its own column.

## 📝 Instructions:

1. Open `customers.json` to see the data. One of the customers has no address.

2. Save them in `customers.csv` with the columns `name`, `street` and `city`.

3. If a customer has no address, leave the two cells empty.

## 📎 Expected result:

`customers.csv`:

```text
name,street,city
Ana Torres,Sol 4,Madrid
Luis Reyes,"Calle 10, 25",Medellín
Mei Lin,,
```

## 💡 Hints:

+ Create a new dictionary for each row, with the three columns.

+ `customer.get("address", {})` gives you an empty dictionary if there is no address, and you can use `.get` on it too.
