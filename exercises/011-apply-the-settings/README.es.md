# `011` Aplicar la configuración

Un museo tiene sus entradas en `tickets.csv` y las reglas de su descuento en `settings.yaml`. Cuando el descuento cambia, el museo solo edita el YAML. Nadie toca el código.

## 📝 Instrucciones:

1. Abre los dos archivos para ver los datos.

2. Lee los dos y calcula el precio final de cada entrada:
   - Si su `type` está en la lista `discounted_types`, descuenta el `discount_percent`.
   - Si no, el precio es el mismo.

3. Guarda el resultado en `final_prices.json`: una lista de diccionarios con `name` y `final_price`. Redondea el precio a 2 decimales.

4. No escribas el porcentaje ni los tipos en tu código: vienen del YAML.

## 📎 Resultado esperado:

El principio de `final_prices.json`:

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

## 💡 Pistas:

+ Con un descuento del 25 por ciento pagas el 75 por ciento: `price * (100 - percent) / 100`.

+ El precio del CSV es un texto. El porcentaje del YAML ya es un número.
