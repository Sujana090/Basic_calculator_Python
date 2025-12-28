# Basic Calculator using Python
def calculator():
    print("Basic Calculator")
    print("Operations: +  -  *  /")
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        op = input("Enter operator (+, -, *, /): ")
        if op == '+':
            print("Result:", a + b)
        elif op == '-':
            print("Result:", a - b)
        elif op == '*':
            print("Result:", a * b)
        elif op == '/':
            if b != 0:
                print("Result:", a / b)
            else:
                print("Error: Division by zero")
        else:
            print("Invalid operator")
    except ValueError:
        print("Invalid input")
calculator()
