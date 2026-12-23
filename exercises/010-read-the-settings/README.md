# `010` Read the Settings

A bar organizes a trivia night. The settings are in `settings.yaml`, so anyone can change them without touching the code.

**YAML** is a text format made to be easy for people to read. When Python loads it, each value already has its type: a number is a number, `true` is `True`, and a list is a list.

## 📝 Instructions:

1. Open `settings.yaml` to see the data, and click **Run**. Now the program reads the file as plain text.

2. Change `load_settings(path)` so it returns a dictionary with the settings. Use `yaml.safe_load`.

3. Complete `total_minutes(settings)`: it returns how many minutes all the rounds last.

4. Complete `first_prize(settings)`: it returns the first prize.

## 📎 Expected result:

```text
60
Dinner for two
```

## 💡 Hints:

+ `yaml.safe_load(file)` receives the open file and returns the data.

+ In YAML, the spaces at the beginning of a line mean "inside". `first` is inside `prizes`, so it becomes a dictionary inside another one.

+ You don't need `int()`: the numbers are numbers already.
