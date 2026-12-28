# `04.1` Count On

Como has visto en el ejercicio anterior, tu lista puede ser una mezcla de diferentes tipos de datos.

¿Serías tan amable de añadir todos los elementos con tipo de dato `dict` y `list` de la lista `my_list` en una nueva lista llamada `new_list`?

## 📝 Instrucciones:

1. Itera la lista dada (`my_list`).

2. Añade los elementos cuyo tipo de dato sea `dict` o `list` a una nueva lista llamada `new_list`.

3. Imprime la variable `new_list`.

## 💡 Pistas:

+ Recuerda que puedes saber el tipo de dato de una variable o valor con la función `type()`

+ Para más información sobre la función `type()`: https://www.w3schools.com/python/ref_func_type.asp

Así es como puedes imprimir TODOS los elementos:

```py
my_list = [42, True, "towel", [2,1], 'hello', 34.4, {"name": "juan"}]

for x in my_list:
    print(x)
```

## 💻 Resultado esperado:

```py
[[2, 1], {'name': 'juan'}]
```
