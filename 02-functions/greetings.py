def main():
    name: str = input("What is your name? ")
    age: int = int(input("How old are you? "))
    print(greet(name, age))                          # uses default "Hello"
    print(greet(name, age, greeting="Hey there"))

def greet(name: str, age: int, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}! You are {age} years old."

if __name__ == "__main__":
    main()
