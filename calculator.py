import sys
from typing import Union


SUPPORTED_OPERATORS = {"+", "-", "*", "/"}


def calculate(a: Union[int, float], b: Union[int, float], op: str) -> float:
    """Compute a op b for + - * /; raise ValueError for invalid op or div by zero."""
    if op not in SUPPORTED_OPERATORS:
        raise ValueError(f'invalid operator: {op}. supported operators are: +, -, *, /')

    a = float(a)
    b = float(b)

    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    # op == "/"
    if b == 0:
        raise ValueError("division by zero")
    return a / b


def _print_usage() -> None:
    print(
        "Usage: python calculator.py <a> <op> <b>\n"
        "  <a>, <b>: numbers (int or float)\n"
        "  <op>: one of +, -, *, /",
        file=sys.stderr,
    )


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint returning process exit code."""
    if argv is None:
        argv = sys.argv[1:]

    if len(argv) != 3:
        _print_usage()
        return 2

    a_str, op, b_str = argv
    try:
        a = float(a_str)
        b = float(b_str)
    except ValueError:
        print("Error: a and b must be numbers.", file=sys.stderr)
        return 2

    try:
        result = calculate(a, b, op)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    # print result to stdout for piping/consumption
    # Keep trailing newline like typical CLIs
    if result.is_integer():
        # Display integers without .0 for nicer UX
        print(int(result))
    else:
        print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
