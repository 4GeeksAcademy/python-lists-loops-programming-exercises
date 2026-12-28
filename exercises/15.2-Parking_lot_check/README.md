# `15.2` Parking Lot

We can use a 2 dimensional list (matrix) to represent the current state of a parking lot like this:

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

Each number is the state of a position:

+ `1`: occupied slot.
+ `2`: available slot.
+ `0`: it is not a parking slot.

## 📝 Instructions:

1. Create a function `get_parking_lot()` that receives the matrix and returns a dictionary with `total_slots`, `available_slots` and `occupied_slots` like the following (these are the values for the parking lot above):

```python
state = {
    "total_slots": 24,
    "available_slots": 3,
    "occupied_slots": 21
}
```

## 💡 Hints:

- Declare the key names to store the values.

- You have to do a nested loop.

- Use a conditional to compare the value of each position.
