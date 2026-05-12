# sample2

This repo includes a simple calculator CLI as an example utility.

Usage:

```
python calculator.py <a> <op> <b>
```

- `<a>`, `<b>`: numbers (int or float)
- `<op>`: one of `+`, `-`, `*`, `/`

Examples:

```
python calculator.py 2 + 3      # 5
python calculator.py 10 / 2     # 5
python calculator.py 7 % 2      # Error: invalid operator
```

Invalid operators are handled gracefully with an error message and non-zero exit code.
