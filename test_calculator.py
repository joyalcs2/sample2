import os
import subprocess
import sys
import pytest

from calculator import calculate


def test_calculate_add():
    assert calculate(2, 3, "+") == 5


def test_calculate_invalid_operator():
    with pytest.raises(ValueError):
        calculate(2, 3, "%")


def run_cli(*args):
    script = os.path.join(os.path.dirname(__file__), "calculator.py")
    cmd = [sys.executable, script, *map(str, args)]
    cp = subprocess.run(cmd, capture_output=True, text=True)
    return cp.returncode, cp.stdout.strip(), cp.stderr.strip()


def test_cli_success():
    code, out, err = run_cli(2, "+", 3)
    assert code == 0
    assert out == "5"
    assert err == ""


def test_cli_invalid_operator_graceful():
    code, out, err = run_cli(2, "%", 3)
    assert code == 1
    assert out == ""
    assert "invalid operator" in err.lower()
