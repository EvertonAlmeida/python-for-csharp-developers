# Exercises — Variables and Types

These exercises reinforce what you learned in this lesson. Try to solve them without looking at the lesson README — use what you remember, and check back only if you're stuck.

**How to work on these:** Open [practice.py](practice.py) — it already contains function stubs for each exercise. Implement them there (or copy it to `solution.py` if you want a private copy, which is gitignored).

## Exercise 1: Personal info script

Implement `exercise_1_personal_info()` in `practice.py` so that it:

1. Asks the user for their name, age, and favorite programming language
2. Stores each in a variable with a type hint
3. Prints a message using an f-string that includes all three values

Example output:

```text
What is your name? Everton
How old are you? 30
Favorite language? C#
Hi Everton! You're 30 years old and your favorite language is C#.
```

## Exercise 2: Type exploration

Implement `exercise_2_types()` in `practice.py` so that it:

1. Creates variables of five different types: `str`, `int`, `float`, `bool`, and `list`
2. Prints each variable along with its type using the built-in `type()` function

Hint: `type()` in Python is similar to `.GetType()` in C#.

Expected output should look something like:

```text
Everton is <class 'str'>
30 is <class 'int'>
99.5 is <class 'float'>
True is <class 'bool'>
[1, 2, 3] is <class 'list'>
```

## Exercise 3: Simple calculator

Implement `exercise_3_calculator()` in `practice.py` so that it:

1. Asks the user for two numbers (handle them as `float`)
2. Prints the result of adding, subtracting, multiplying, and dividing them
3. Use type hints on your variables

Think about: what happens if the user enters `0` as the second number and you try to divide?
