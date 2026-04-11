# Exercises — Functions

Practice writing Python functions. Focus on clean signatures, type hints, and separating logic from I/O.

**How to work on these:** Copy [practice.py](practice.py) to `solution.py` (gitignored, stays private) and implement the functions there.

**How to verify your work:** This lesson includes a [test_exercises.py](test_exercises.py) file with pytest tests that check each function. Once you've set up pytest (see [00-setup](../00-setup/#virtual-environments-and-pytest-optional-recommended)), run:

```bash
cd 02-functions
pytest
```

Tests will fail at first — that's expected. Your job is to turn them green, one exercise at a time. If you get stuck, read the failing test to understand what the function is expected to do.

## Exercise 1: Temperature converter

Implement these two functions in `practice.py`:

1. `celsius_to_fahrenheit(celsius: float) -> float` — converts Celsius to Fahrenheit
2. `fahrenheit_to_celsius(fahrenheit: float) -> float` — converts Fahrenheit to Celsius

The formulas:

- F = C * 9/5 + 32
- C = (F - 32) * 5/9

Then wire up `main()` to ask the user for a temperature and direction to convert, and print the result.

## Exercise 2: String utilities

Implement these three functions in `practice.py`:

1. `reverse_string(text: str) -> str` — returns the string reversed
2. `count_vowels(text: str) -> int` — returns the number of vowels (a, e, i, o, u)
3. `is_palindrome(text: str) -> bool` — returns True if the string reads the same forwards and backwards

Hint: Python has some very concise ways to do all three of these. Try to figure them out before looking anything up.

## Exercise 3: Refactor into functions

Take the calculator you built in lesson 01's exercises and refactor it into functions inside `practice.py`:

1. Implement `add`, `subtract`, `multiply`, and `divide`
2. Each function takes two `float` parameters and returns a `float`
3. `divide` has a default parameter for what to return when dividing by zero
4. `main()` handles all the user input/output

This is the same pattern you'd follow in C# — keep your logic testable and your I/O in one place.
