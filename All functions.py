print("Welcome to calculator")

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

try:
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Enter choice (1/2/3/4): ")

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == '1':
        print(f"{num1}+ {num2} = {add(num1, num2)}")
    elif choice == '2':
        print(f"{num1}-{num2} = {subtract(num1, num2)}")
    elif choice == '3':
        print(f"{num1}*{num2} = {multiply(num1, num2)}")
    elif choice == '4':
        print(f"{num1} / {num2} = {divide(num1, num2)}")
    else:
        print("Invalid input")

except ValueError:
    print("Invalid input. Please enter numeric values.")

except ZeroDivisionError:
    print("Enter a non-zero value for the second number when performing division.")

