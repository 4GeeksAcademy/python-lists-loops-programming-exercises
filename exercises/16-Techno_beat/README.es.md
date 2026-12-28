# `16` Techno Beats

Estás trabajando con un DJ que necesita un programa que pueda crear ritmos para sus canciones.

## 📝 Instrucciones:

1. Crea una función `lyrics_generator` que reciba una lista y devuelva un string. La lista pasada a la función será algo como esto:

```py
[0,0,1,1,0,0,0]
```

2. Por cada `0` añade el string `Boom`.

3. Por cada `1` añade el string `Drop the bass`.

4. **Adicionalmente**, si encuentras un `1` tres veces seguidas, también debes añadir el string `!!!Break the bass!!!`.

## 💡 Pistas:

- Recuerda usar variables auxiliares.

- Declara una variable para almacenar tu string.

- Declara una variable para contar cuántos `1` seguidos has encontrado y reiníciala cuando encuentres un `0`.

## 💻 Resultado esperado:

```text
Boom Boom Drop the bass Drop the bass Boom Boom Boom
Boom Boom Drop the bass Drop the bass Drop the bass !!!Break the bass!!! Boom Boom Boom
Boom Boom Boom
Drop the bass Boom Drop the bass
Drop the bass Drop the bass Drop the bass !!!Break the bass!!!
```
