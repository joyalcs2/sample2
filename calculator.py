"""Simple calculator operations."""

def calculate(a, b, op):
    """Compute result of a op b for +, -, *, /."""
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            raise ValueError("division by zero is not allowed")
        return a / b
    raise ValueError("unsupported operator; use one of +, -, *, /")
