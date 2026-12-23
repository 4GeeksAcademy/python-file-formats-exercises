# `009` Direcciones planas

Una empresa de envíos quiere un CSV con las direcciones de sus clientes. Los datos están en un JSON y cada dirección es un diccionario **dentro** del cliente:

```json
{"name": "Ana Torres", "address": {"street": "Sol 4", "city": "Madrid"}}
```

Un CSV no tiene diccionarios dentro. Tienes que **aplanar** los datos: mover lo que está dentro a su propia columna.

## 📝 Instrucciones:

1. Abre `customers.json` para ver los datos. Uno de los clientes no tiene dirección.

2. Guárdalos en `customers.csv` con las columnas `name`, `street` y `city`.

3. Si un cliente no tiene dirección, deja las dos celdas vacías.

## 📎 Resultado esperado:

`customers.csv`:

```text
name,street,city
Ana Torres,Sol 4,Madrid
Luis Reyes,"Calle 10, 25",Medellín
Mei Lin,,
```

## 💡 Pistas:

+ Crea un diccionario nuevo para cada fila, con las tres columnas.

+ `customer.get("address", {})` te da un diccionario vacío si no hay dirección, y en él también puedes usar `.get`.
