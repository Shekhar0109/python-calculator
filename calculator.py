def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "ERR"
    return a / b

def calculator():
    while True:
        try:
            a = float(input("Enter first number: "))
            op = input("Enter operator (+, -, *, /): ")
            b = float(input("Enter second number: "))
            
            if op == '+':
                print("Result:", add(a, b))
            elif op == '-':
                print("Result:", subtract(a, b))
            elif op == '*':
                print("Result:", multiply(a, b))
            elif op == '/':
                print("Result:", divide(a, b))
            else:
                print("Invalid operator")
        except Exception as e:
            print("Error:", e)
        cont = input("Continue? (y/n): ")
        if cont.lower() != 'y':
            break

if __name__ == "__main__":
    calculator()
