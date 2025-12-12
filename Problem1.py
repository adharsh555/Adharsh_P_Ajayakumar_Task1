class Calculator:
    def operate(self, a, b, operation):
        if operation == 'add':
            return a + b
        elif operation == 'subtract':
            return a - b
        elif operation == 'multiply':
            return a * b
        elif operation == 'divide':
            if b == 0:
                raise ValueError("Cannot divide by zero.")
            return a / b
        else:
            raise ValueError("Invalid operation. Use 'add', 'subtract', 'multiply', or 'divide'.")

if __name__ == "__main__":
    calc = Calculator()
    print("Addition: 5 + 3 =", calc.operate(5, 3, 'add'))
    print("Subtraction: 5 - 3 =", calc.operate(5, 3, 'subtract'))
    print("Multiplication: 5 * 3 =", calc.operate(5, 3, 'multiply'))
    print("Division: 5 / 3 =", calc.operate(5, 3, 'divide'))