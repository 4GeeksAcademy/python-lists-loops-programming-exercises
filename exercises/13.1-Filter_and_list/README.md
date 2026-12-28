# `13.1` Filter list

This is another example using `filter()` with a list in Python.

For example, this algorithm filters the `all_numbers` list and returns a new list with only the odd numbers:

```py
all_numbers = [23,12,35,5,3,2,3,54,3,21,534,23,42,1]

def my_function(number):
    return number % 2 == 1

odd_numbers = list(filter(my_function, all_numbers))
print(odd_numbers)
```

## 📝 Instructions:

1. Complete the code to create the `resulting_names` list with only the names that start with the letter "R".

2. Use the `filter()` function.

## 💻 Expected result:

```py
['Romario', 'Roosevelt']
```
