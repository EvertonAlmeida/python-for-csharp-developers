# Lesson 02 — Functions

You already know how to write methods in C#. Python functions work the same way conceptually — they take input, do something, and (optionally) return output. The syntax is just lighter.

## How you write a method in C\#

```csharp
public static string Greet(string name, int age, string greeting = "Hello")
{
    return $"{greeting}, {name}! You are {age} years old.";
}
```

A lot of ceremony: access modifier, `static`, return type, curly braces. It works, but it's verbose.

## How you write a function in Python

```python
def greet(name: str, age: int, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}! You are {age} years old."
```

Same logic, less boilerplate. Let's break down what's different.

## Key differences

### 1. `def` instead of access modifiers

No `public`, `private`, `static`, or `void`. Just `def` (short for "define"), followed by the function name.

```python
def say_hello():
    print("Hello!")
```

Everything in Python is public by default. If you want to signal "this is internal", prefix the name with an underscore (`_helper_function`), but it's a convention — not enforced.

### 2. Return type hints with `->`

The `-> str` after the parentheses is a **return type hint**. It tells readers (and editors) what the function returns.

```python
def add(a: int, b: int) -> int:
    return a + b
```

This is the equivalent of declaring the return type in C#'s method signature. Like parameter type hints, it's advisory — Python won't throw an error if you return the wrong type.

### 3. Default parameters

Works exactly like C#:

```python
def greet(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}!"
```

```csharp
// C# equivalent
public static string Greet(string name, string greeting = "Hello")
{
    return $"{greeting}, {name}!";
}
```

Same rule applies: default parameters must come after required parameters.

### 4. Named arguments (keyword arguments)

In C#, you can call methods with named arguments:

```csharp
Greet(name: "Everton", greeting: "Hey");
```

Python does the same thing — and it's used much more commonly:

```python
greet(name="Everton", greeting="Hey")
```

Named arguments make your code readable, especially when a function has multiple parameters of the same type. You'll see these everywhere in Python libraries.

### 5. The `main()` pattern

In C#, the entry point is well-defined:

```csharp
class Program
{
    static void Main(string[] args)
    {
        // ...
    }
}
```

Python doesn't have a built-in entry point, but there's a strong convention:

```python
def main():
    name = input("What is your name? ")
    print(greet(name))

if __name__ == "__main__":
    main()
```

The `if __name__ == "__main__"` block runs only when you execute the file directly (`python3 myfile.py`). If someone imports your file as a module, the block is skipped. Think of it as Python's version of `static void Main` — it's the agreed-upon entry point.

### 6. Functions are just values

This is a big one. In Python, functions are first-class objects. You can assign them to variables, pass them to other functions, and return them from functions.

```python
def shout(text: str) -> str:
    return text.upper() + "!"

yell = shout  # no parentheses — we're assigning the function, not calling it
print(yell("hello"))  # HELLO!
```

C# has delegates and `Func<>` for this, but in Python it's just how things work — no special syntax needed.

## Key takeaways

- `def` replaces all of C#'s method declaration keywords.
- `-> str` is the return type hint — advisory, not enforced.
- Default parameters and named arguments work like C# but are used more often.
- `if __name__ == "__main__"` is Python's entry point convention.
- Functions are values — you can pass them around without special syntax.
- Keep I/O in `main()` and logic in separate functions — same clean separation you'd do in C#.

## Now practice

Reading is not enough — you need to write the code yourself to make it stick. Head over to [EXERCISES.md](EXERCISES.md) for a set of hands-on tasks covering everything in this lesson. The starter file [practice.py](practice.py) has function stubs ready for you to implement, and [test_exercises.py](test_exercises.py) has pytest tests you can run to verify your work — red-green feedback, no waiting for a review.

---

Next up: [03-collections](../03-collections/) — lists, dicts, tuples, and how they map to what you know.
