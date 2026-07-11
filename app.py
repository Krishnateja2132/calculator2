def calculator(a, b, c, operation):
    if operation == 1:
        return a + b + c
    elif operation == 2:
        return (a - b) - c
    elif operation == 3:
        return a * b * c 
    elif operation == 4:
        if b != 0:
            return a / b
        return "Cannot divide by zero"
    else:
        return "Invalid choice"

print("Calculator")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
choice = int(input("Choose an operation : "))
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

result = calculator(a, b, c, choice)
print("Result:", result)