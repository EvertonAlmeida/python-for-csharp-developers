"""Tests for the exercises in lesson 02 — Functions.

Imports your implementation from solution.py if it exists, otherwise
falls back to practice.py (which has starter stubs that will make
the tests fail).

To run:
    cd 02-functions
    pytest

Workflow:
    1. Copy practice.py to solution.py
    2. Implement the functions in solution.py
    3. Run pytest and iterate until everything is green
"""

import pytest

try:
    from solution import (
        add,
        celsius_to_fahrenheit,
        count_vowels,
        divide,
        fahrenheit_to_celsius,
        is_palindrome,
        multiply,
        reverse_string,
        subtract,
    )
except ImportError:
    from practice import (
        add,
        celsius_to_fahrenheit,
        count_vowels,
        divide,
        fahrenheit_to_celsius,
        is_palindrome,
        multiply,
        reverse_string,
        subtract,
    )


# ============================================================
# Exercise 1: Temperature converter
# ============================================================


@pytest.mark.parametrize(
    "celsius, expected_fahrenheit",
    [
        (0, 32),
        (100, 212),
        (-40, -40),  # the one temperature where C and F are equal
        (37, 98.6),
    ],
)
def test_celsius_to_fahrenheit(celsius, expected_fahrenheit):
    assert celsius_to_fahrenheit(celsius) == pytest.approx(expected_fahrenheit)


@pytest.mark.parametrize(
    "fahrenheit, expected_celsius",
    [
        (32, 0),
        (212, 100),
        (-40, -40),
        (98.6, 37),
    ],
)
def test_fahrenheit_to_celsius(fahrenheit, expected_celsius):
    assert fahrenheit_to_celsius(fahrenheit) == pytest.approx(expected_celsius)


# ============================================================
# Exercise 2: String utilities
# ============================================================


def test_reverse_string():
    assert reverse_string("hello") == "olleh"
    assert reverse_string("Python") == "nohtyP"
    assert reverse_string("") == ""
    assert reverse_string("a") == "a"


def test_count_vowels():
    assert count_vowels("hello") == 2
    assert count_vowels("aeiou") == 5
    assert count_vowels("xyz") == 0
    assert count_vowels("") == 0


def test_is_palindrome_true_cases():
    assert is_palindrome("racecar") is True
    assert is_palindrome("level") is True
    assert is_palindrome("a") is True


def test_is_palindrome_false_cases():
    assert is_palindrome("hello") is False
    assert is_palindrome("python") is False


# ============================================================
# Exercise 3: Calculator functions
# ============================================================


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0.5, 1.5) == 2.0


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 5) == -5


def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(-2, 5) == -10


def test_divide():
    assert divide(10, 2) == 5
    assert divide(7, 2) == 3.5


def test_divide_by_zero_returns_default():
    # The default parameter should kick in when b is zero
    assert divide(10, 0) == 0.0
    assert divide(10, 0, default=-1.0) == -1.0
