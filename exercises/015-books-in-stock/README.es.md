# `015` Libros disponibles

Una librería quiere enviar a sus clientes un CSV con los libros que pueden comprar hoy. El archivo completo también tiene datos que los clientes no deben ver, como el coste de cada libro.

Tienes que elegir las **filas** (solo algunos libros) y las **columnas** (solo algunos datos).

## 📝 Instrucciones:

1. Abre `inventory.csv` para ver los datos.

2. Crea `available.csv` solo con los libros que tienen al menos una unidad en `stock`.

3. El archivo nuevo tiene solo las columnas `title`, `author` y `price`, en este orden.

4. No cambies `inventory.csv`.

## 📎 Resultado esperado:

`available.csv`:

```text
title,author,price
The Quiet Harbor,Nora Vidal,14.50
"Salt, Bread and Rain",Iván Peña,9.90
Night Trains,Oda Berg,21.00
```

## 💡 Pistas:

+ `"0"` es un texto. Conviértelo con `int()` antes de compararlo.

+ Crea un diccionario nuevo con las tres columnas. Si le das a `DictWriter` un diccionario con más claves, se detiene con un error.

+ El precio puede seguir siendo texto: solo lo copias.
