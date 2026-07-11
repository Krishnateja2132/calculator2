def calculator(a, b, operation):
    if operation == 1:
        return a + b
    else:
        return "Invalid choice"

print("Calculator")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = int(input("Choose an operation (1-4): "))

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

result = calculator(a, b, choice)
print("Result:", result)