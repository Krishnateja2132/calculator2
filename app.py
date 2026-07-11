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

continue_calculation = 'yes'

while continue_calculation == 'yes':
    print("\nChoose an operation:")
    print("1. add")
    print("2. subtract")
    print("3. multiply")
    print("4. divide")

    choice = int(input("Choose an operation : "))
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    c = float(input("Enter third number: "))

    result = calculator(a, b, c, choice)
    print("Result:", result)

    continue_calculation = input("\nDo you want to continue? (yes/no): ")