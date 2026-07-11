def calculator(a, b, operation):
    if operation == 'Add':
        return a + b
    else:
        return "Invalid choice"

print("Calculator")
print("Add")

choice = input("Choose an operation : ")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

result = calculator(a, b, choice)
print("Result:", result)