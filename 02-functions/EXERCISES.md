# Exercises — Functions

Practice writing Python functions. Focus on clean signatures, type hints, and separating logic from I/O.

## Exercise 1: Temperature converter

Create a file called `temperature.py` with two functions:

1. `celsius_to_fahrenheit(celsius: float) -> float` — converts Celsius to Fahrenheit
2. `fahrenheit_to_celsius(fahrenheit: float) -> float` — converts Fahrenheit to Celsius

The formulas:

- F = C * 9/5 + 32
- C = (F - 32) * 5/9

Add a `main()` function that asks the user for a temperature and which direction to convert, then prints the result.

## Exercise 2: String utilities

Create a file called `string_utils.py` with these functions:

1. `reverse_string(text: str) -> str` — returns the string reversed
2. `count_vowels(text: str) -> int` — returns the number of vowels (a, e, i, o, u)
3. `is_palindrome(text: str) -> bool` — returns True if the string reads the same forwards and backwards

Hint: Python has some very concise ways to do all three of these. Try to figure them out before looking anything up.

## Exercise 3: Refactor into functions

Take the calculator you built in lesson 01's exercises and refactor it:

1. Create separate functions for `add`, `subtract`, `multiply`, and `divide`
2. Each function should take two `float` parameters and return a `float`
3. The `divide` function should have a default parameter for what to return when dividing by zero
4. `main()` should handle all the user input/output

This is the same pattern you'd follow in C# — keep your logic testable and your I/O in one place.
