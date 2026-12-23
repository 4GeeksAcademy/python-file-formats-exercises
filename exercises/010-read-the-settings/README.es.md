# `010` Lee la configuración

Un bar organiza una noche de trivia. La configuración está en `settings.yaml`, para que cualquiera pueda cambiarla sin tocar el código.

**YAML** es un formato de texto pensado para que las personas lo lean con facilidad. Cuando Python lo carga, cada valor ya tiene su tipo: un número es un número, `true` es `True` y una lista es una lista.

## 📝 Instrucciones:

1. Abre `settings.yaml` para ver los datos y haz clic en **Run**. Ahora el programa lee el archivo como texto simple.

2. Cambia `load_settings(path)` para que retorne un diccionario con la configuración. Usa `yaml.safe_load`.

3. Completa `total_minutes(settings)`: retorna cuántos minutos duran todas las rondas.

4. Completa `first_prize(settings)`: retorna el primer premio.

## 📎 Resultado esperado:

```text
60
Dinner for two
```

## 💡 Pistas:

+ `yaml.safe_load(file)` recibe el archivo abierto y retorna los datos.

+ En YAML, los espacios al principio de una línea significan "dentro de". `first` está dentro de `prizes`, así que se convierte en un diccionario dentro de otro.

+ No necesitas `int()`: los números ya son números.
