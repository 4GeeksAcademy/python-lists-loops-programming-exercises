# `12` Map a list

La función `map()` aplica una función dada a cada elemento de un "iterable" (ya sea lista, tupla, etc.) y devuelve un *map object* con los resultados.

### La sintaxis de map() es:
 
```py
map(función, iterable, ...)
```

#### Parámetros de map():

- **función:** La función `map()` pasa cada elemento del iterable a esta función.

- **iterable:** iterable que será mapeado. Puedes pasarle más de un iterable a la función `map()`.

#### Valor devuelto por map():

La función `map()` devuelve un *map object*, no una lista.

Ese valor se puede pasar a funciones como `list()` (para crear una lista), `set()` (para crear un conjunto) y así.

## 📝 Instrucciones:

1. Usando la misma lógica, agrega el código necesario para convertir una lista de valores Celsius en Fahrenheit dentro de la función `map()`.

## 💻 Resultado esperado:

```py
[28.4, 93.2, 132.8, 14.0]
```

## 💡 Pista:

+ Para convertir de Celsius a Fahrenheit, multiplica la temperatura en Celsius por 9/5 y luego súmale 32.

```text
(°C * 9/5) + 32
```
