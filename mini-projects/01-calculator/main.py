"""
Mini-Project 01: Arithmetic Calculator
Provides arithmetic functions with division-by-zero protection.
"""

def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b

def power(a: float, b: float) -> float:
    return a ** b

def calculate(op: str, a: float, b: float) -> float:
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
        "^": power
    }
    if op not in operations:
        raise ValueError(f"Unsupported operator '{op}'. Valid: {list(operations.keys())}")
    return operations[op](a, b)

if __name__ == "__main__":
    print("Testing Calculator:")
    print(" 10 + 5 =", calculate("+", 10, 5))
    print(" 20 - 7 =", calculate("-", 20, 7))
    print(" 6 * 8  =", calculate("*", 6, 8))
    print(" 42 / 7 =", calculate("/", 42, 7))
    print(" 2 ^ 8  =", calculate("^", 2, 8))
