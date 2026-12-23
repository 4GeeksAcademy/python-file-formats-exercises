# `003` Libros a JSON

Una biblioteca exportó sus libros a un archivo **CSV**, `books.csv`. Una nueva web necesita los mismos datos en **JSON**.

En un archivo CSV, la primera línea tiene los nombres de las columnas. `csv.DictReader` los usa como claves y te da un diccionario por cada fila:

```py
{"title": "The Quiet Harbor", "author": "Nora Vidal", "language": "English"}
```

## 📝 Instrucciones:

1. Abre `books.csv` para ver los datos y haz clic en **Run**. El programa ya lee el archivo.

2. Guarda la lista `books` en un archivo nuevo llamado `books.json`, junto a `app.py`. La ruta está preparada en `OUTPUT_PATH`.

3. No cambies `books.csv`.

## 📎 Resultado esperado:

El principio de `books.json`:

```json
[
  {
    "title": "The Quiet Harbor",
    "author": "Nora Vidal",
    "language": "English"
  },
```

## 💡 Pistas:

+ Abre el archivo nuevo con `"w"` y `encoding="utf-8"`.

+ `json.dump(data, file, indent=2, ensure_ascii=False)` escribe los datos en el archivo. `indent=2` hace que sea fácil de leer y `ensure_ascii=False` mantiene los acentos tal como son.

+ Un título tiene comas dentro. `DictReader` sabe leerlo, pero `line.split(",")` lo rompería.
