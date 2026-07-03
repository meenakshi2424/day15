class Calculator:
    def add(a, b):
        return a + b
    def subtract(a, b):
        return a - b
    def multiply(a, b):
        return a * b
    def divide(a, b):
        if b == 0:
            return "Division by zero is not allowed."
        return a / b

a = 20
b = 5

print("Addition:", Calculator.add(a, b))
print("Subtraction:", Calculator.subtract(a, b))
print("Multiplication:", Calculator.multiply(a, b))
print("Division:", Calculator.divide(a, b))