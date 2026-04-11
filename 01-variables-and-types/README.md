# Lesson 01 — Variables and Types

In C#, you're used to being explicit about types. Every variable has a declared type, the compiler enforces it, and that's that. Python takes a different approach — and it's not as scary as it sounds.

## How you declare variables in C\#

```csharp
string name = "Everton";
int age = 30;
bool isActive = true;
double score = 99.5;
var message = "Hello"; // compiler infers the type
```

Every variable has a type, declared upfront. The compiler catches type mismatches at build time.

## How you declare variables in Python

```python
name = "Everton"
age = 30
is_active = True
score = 99.5
message = "Hello"
```

That's it. No `string`, no `int`, no `var`. Python figures out the type at runtime based on what you assign.

## Key differences

### 1. No type keywords required

Python is **dynamically typed** — the type is attached to the *value*, not the *variable*. A variable is just a name pointing to a value. You can even reassign it to a different type (though you probably shouldn't).

```python
x = 10       # x is an int
x = "hello"  # now x is a str — Python won't stop you
```

In C#, this would be a compile error. In Python, it's legal but considered bad practice.

### 2. Naming conventions

| C#                       | Python                          |
| ------------------------ | ------------------------------- |
| `camelCase` for locals   | `snake_case` for everything     |
| `PascalCase` for methods | `snake_case` for functions      |
| `bool isActive`          | `is_active = True`              |
| `true` / `false`         | `True` / `False` (capitalized!) |

### 3. Type hints — optional but recommended

Python 3.5+ supports **type hints**. They don't enforce anything at runtime, but they make your code self-documenting and let editors give you autocomplete and warnings.

```python
name: str = "Everton"
age: int = 30
is_active: bool = True
score: float = 99.5
```

Think of these like C#'s type declarations, but *advisory* instead of *enforced*. They're especially useful when coming from C# because they make Python code feel familiar and readable.

### 4. Getting user input

In C#, you read from the console like this:

```csharp
string name = Console.ReadLine();
int age = int.Parse(Console.ReadLine());
```

In Python:

```python
name = input("What is your name? ")
age = int(input("How old are you? "))
```

`input()` always returns a `str`, just like `Console.ReadLine()`. If you need a number, wrap it with `int()` or `float()` — the equivalent of `int.Parse()`.

### 5. Printing output

```csharp
// C#
Console.WriteLine($"Hello, {name}! You are {age} years old.");
```

```python
# Python
print(f"Hello, {name}! You are {age} years old.")
```

Python's f-strings work almost identically to C#'s string interpolation (`$""`). The only difference: `f` instead of `$`, and single or double quotes.

## Key takeaways

- Python doesn't require type declarations — but you can add type hints for clarity.
- `True`/`False` are capitalized (unlike C#'s lowercase `true`/`false`).
- Use `snake_case` for everything in Python.
- `input()` is `Console.ReadLine()`. It always returns a string.
- f-strings (`f"..."`) are Python's equivalent of C# string interpolation (`$"..."`).

## Now practice

Reading is not enough — you need to write the code yourself to make it stick. Head over to [EXERCISES.md](EXERCISES.md) for a set of hands-on tasks covering everything in this lesson. The starter file [practice.py](practice.py) already has function stubs ready for you to implement.

---

Next up: [02-functions](../02-functions/) — parameters, defaults, and named arguments.
