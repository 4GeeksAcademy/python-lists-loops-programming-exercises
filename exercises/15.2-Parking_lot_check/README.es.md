# `15.2` Parking Lot

Podemos usar una lista bidimensional (matriz) para representar el estado actual de un estacionamiento:

![Parking lot](../../.learn/assets/ex15.2.png)
  

```py
parking_state = [
  [1,0,1,1,0,1],
  [2,0,1,1,0,1],
  [1,0,2,1,0,1],
  [1,0,1,1,0,1],
  [1,0,1,1,0,2],
  [1,0,1,1,0,1],
]
```

Cada número es el estado de una posición:

+ `1`: puesto ocupado.
+ `2`: puesto disponible.
+ `0`: no es un puesto de estacionamiento.

## 📝 Instrucciones:

1. Crea una función `get_parking_lot()` que reciba la matriz y devuelva un diccionario con `total_slots` (cantidad total de puestos), `available_slots` (puestos disponibles) y `occupied_slots` (puestos ocupados), así (estos son los valores del estacionamiento de arriba):

```py
state = {
    "total_slots": 24,
    "available_slots": 3,
    "occupied_slots": 21
}
```

## 💡 Pistas:

- Declara las claves para almacenar los valores.
  
- Tienes que hacer un bucle anidado.

- Usa un condicional para comparar el valor de cada posición.
