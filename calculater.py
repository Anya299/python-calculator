# Python 3 Unique Simple Calculator

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero."
    return a / b

def power(a, b):
    return a ** b

# Map operator symbols to functions
operations = {
    '+': add,
    '-': subtract,
    '*': multiply,
    '/': divide,
    '^': power
}

print("Welcome to the Python 3 Unique Calculator!")
print("Available operations: +, -, *, /, ^")
print("Type 'exit' to quit.\n")

while True:
    user_input = input("Enter calculation (e.g., 5 + 3): ")
    
    if user_input.lower() == 'exit':
        print("Goodbye!")
        break

    try:
        a, op, b = user_input.split()
        a, b = float(a), float(b)

        if op in operations:
            result = operations[op](a, b)
            print(f"Result: {result}\n")
        else:
            print("Invalid operator! Please use +, -, *, /, or ^\n")

    except ValueError:
        print("Invalid input format! Use: number operator number\n")
    except Exception as e:
        print(f"Error: {e}\n")
