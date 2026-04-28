#!/usr/bin/env python3
"""Simple command-line calculator."""

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

def main():
    operations = {
        '1': ('Add', add),
        '2': ('Subtract', subtract),
        '3': ('Multiply', multiply),
        '4': ('Divide', divide)
    }

    print("\n=== Python Calculator ===")
    while True:
        print("\nChoose operation:")
        for key, (name, _) in operations.items():
            print(f"{key}. {name}")
        print("5. Exit")

        choice = input("Enter choice (1-5): ").strip()
        if choice == '5':
            print("Goodbye!")
            break

        if choice not in operations:
            print("Invalid choice, please try again.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

        _, func = operations[choice]
        result = func(num1, num2)
        print(f"Result: {result}")

if __name__ == "__main__":
    main()
