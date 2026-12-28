# `16` Techno Beats

You are working with a DJ, and he needs a program that can create beats for his songs.

## 📝 Instructions:

1. Create a function called `lyrics_generator` that receives a list and returns a string. The list passed to the function will be something like this:

```py
[0,0,1,1,0,0,0]
```

2. For each `0` you will add `Boom` to the string.

3. For each `1` you will add `Drop the bass` to the string.

4. **In addition**, if you find the number `1` three times in a row, you should ALSO ADD `!!!Break the bass!!!` to the string.

## 💡 Hints:

- Remember to use auxiliary variables.

- Declare a variable to store your strings.

- Declare a variable to count how many `1` you have found in a row, and reset it when you find a `0`.

## 💻 Expected result:

```text
Boom Boom Drop the bass Drop the bass Boom Boom Boom
Boom Boom Drop the bass Drop the bass Drop the bass !!!Break the bass!!! Boom Boom Boom
Boom Boom Boom
Drop the bass Boom Drop the bass
Drop the bass Drop the bass Drop the bass !!!Break the bass!!!
```
