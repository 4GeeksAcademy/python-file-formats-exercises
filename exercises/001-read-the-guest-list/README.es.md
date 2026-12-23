# `001` Leer la lista de invitados

Un amigo te envió los invitados de una fiesta en `guests.txt`, con un nombre en cada línea. Algunas líneas están vacías y algunos nombres tienen espacios de más.

Así se abre un archivo y se recorren sus líneas:

```py
with open(path, encoding="utf-8") as file:
    for line in file:
        print(line)
```

`with` cierra el archivo cuando terminan sus líneas, incluso si algo falla. `encoding="utf-8"` lee bien los acentos en cualquier computadora.

`GUESTS_PATH` ya está preparada en `app.py`: `Path(__file__).parent` es la carpeta donde está `app.py`. Con ella, el programa encuentra el archivo sin importar desde dónde lo ejecutes.

## 📝 Instrucciones:

1. Abre `guests.txt` para ver los datos.

2. Completa `read_guests(path)`. Retorna una lista con los nombres, sin las líneas vacías y sin espacios al principio ni al final.

3. No cambies `guests.txt`.

## 📎 Resultado esperado:

```text
['Ana Torres', 'José Núñez', 'Mei Lin', 'Omar Diaz']
```

## 💡 Pistas:

+ Cada línea termina con un salto de línea invisible. `line.strip()` lo elimina, y también los espacios de más.

+ Un texto vacío cuenta como `False` en un `if`.
