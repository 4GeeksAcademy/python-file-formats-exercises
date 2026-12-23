# `007` Contactos a CSV

Ahora en la dirección contraria: una aplicación guarda sus contactos en **JSON** y alguien los necesita en un **CSV** para abrirlos en una hoja de cálculo.

`csv.DictWriter` escribe diccionarios como filas. Le dices qué columnas tiene el archivo y en qué orden:

```py
with open(path, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["city", "country"])
    writer.writeheader()  # Writes the first line: city,country
    writer.writerows(cities)  # Writes one row for each dictionary
```

Con `newline=""` no aparecen líneas vacías entre las filas en Windows.

## 📝 Instrucciones:

1. Abre `contacts.json`. Las claves no tienen el mismo orden en todos los contactos.

2. Guarda los contactos en `contacts.csv` con las columnas `name`, `email` y `city`, en este orden.

## 📎 Resultado esperado:

`contacts.csv`:

```text
name,email,city
Ana Torres,ana@example.com,Madrid
"Reyes, Luis",luis@example.com,Bogotá
Mei Lin,mei@example.com,Lima
```

## 💡 Pista:

+ `writeheader()` va antes de las filas. Las comillas de `"Reyes, Luis"` las añade `DictWriter`, porque ese nombre tiene una coma.
