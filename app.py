def calculator(a, b, operation):
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    else:
        return "Invalid operation"

if __name__ == "__main__":
    input_string = input()
    operator = input()

    a, b = [int(i) for i in input_string.split(",")]
    print(a, b, operator)

    result = calculator(a, b, operator)
    print(result)