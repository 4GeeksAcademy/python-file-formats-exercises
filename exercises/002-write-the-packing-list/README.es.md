# `002` Escribir la lista de equipaje

Tienes las cosas de un viaje en una lista de Python y las quieres en un archivo de texto para imprimirlo.

Para escribir, abre el archivo con `"w"`:

```py
with open(path, "w", encoding="utf-8") as file:
    file.write("First line\n")
```

`"w"` crea el archivo. Si ya existe, **borra lo que tenía** y empieza de nuevo. `write` no cambia de línea por ti: tienes que escribir `\n` al final.

## 📝 Instrucciones:

1. Completa `save_packing_list(items, path)`. Escribe una línea por cada cosa, con `- ` delante.

2. Haz clic en **Run**. El archivo `packing.txt` aparece junto a `app.py`.

3. Ejecútalo otra vez. El archivo debe tener las mismas tres líneas, no seis.

## 📎 Resultado esperado:

`packing.txt`:

```text
- Passport
- Phone charger
- Sun cream
```

## 💡 Pista:

+ El bucle va **dentro** del `with`, para que el archivo siga abierto.
