# `012` Vacío es null

Una tienda guarda sus plantas en `plants.csv`. Faltan algunas alturas y fechas, porque nadie las apuntó:

```text
name,height_cm,last_watered
Cactus,,2026-03-15
```

Un archivo CSV solo tiene texto, así que una celda vacía llega como `""`. Pero un texto vacío y un valor que **no conocemos** no son lo mismo. JSON tiene una palabra para lo segundo: `null`. En Python es `None`.

## 📝 Instrucciones:

1. Haz clic en **Run** y abre `plants.json`. Las celdas vacías son `""` y las alturas son texto.

2. Completa `clean_plant(row)`. Recibe una fila y retorna un diccionario **nuevo** con las mismas claves:
   - Un `height_cm` o un `last_watered` vacío pasa a ser `None`.
   - Un `height_cm` con valor pasa a ser un número entero.

3. Vuelve a ejecutar el programa y mira el nuevo `plants.json`.

## 📎 Ejemplo:

```py
clean_plant({"name": "Cactus", "height_cm": "", "last_watered": "2026-03-15"})
# {'name': 'Cactus', 'height_cm': None, 'last_watered': '2026-03-15'}
```

En `plants.json` verás `"height_cm": null`.

## 💡 Pistas:

+ `int("")` detiene el programa con un error. Comprueba si el texto está vacío antes de convertirlo.

+ `json.dump` escribe `None` como `null`. No tienes que hacer nada más.

+ No uses `0` para una altura que no conoces: una planta no puede medir 0 cm.
