# `011` Apply the Settings

A museum has its tickets in `tickets.csv`, and the rules of its discount in `settings.yaml`. When the discount changes, the museum only edits the YAML. Nobody touches the code.

## 📝 Instructions:

1. Open the two files to see the data.

2. Read both of them, and calculate the final price of each ticket:
   - If its `type` is in the list `discounted_types`, take off the `discount_percent`.
   - If not, the price is the same.

3. Save the result in `final_prices.json`: a list of dictionaries with `name` and `final_price`. Round the price to 2 decimals.

4. Don't write the percentage or the types in your code: they come from the YAML.

## 📎 Expected result:

The beginning of `final_prices.json`:

```json
[
  {
    "name": "General ticket",
    "final_price": 12.0
  },
  {
    "name": "Student ticket",
    "final_price": 6.0
  },
```

## 💡 Hints:

+ With a discount of 25 percent, you pay 75 percent: `price * (100 - percent) / 100`.

+ The price of the CSV is a text. The percentage of the YAML is already a number.
