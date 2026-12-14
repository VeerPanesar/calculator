def add(a, b):
    return a + b

def subtract (a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a/b

def CircleArea(r):
    if r >= 0:
        return 3.14 * r * r
    else:
        return "Error"

def main():
    while True:
        num1 = float(input("First number : "))
        op = input("Operator (+-*/)")
        num2 = float(input("Second number : "))

        if op == "+":
            print(add(num1, num2))
        elif op == "-":
            print(subtract(num1, num2))
        elif op == "*":
            print(multiply(num1, num2))
        elif op == "/":
            print(divide(num1, num2))
        else:
            print("Unknown operator : ", op)

if __name__ == "__main__":
    main()