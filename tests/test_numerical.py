
import math
import pytest

from mathlab.numerical.bisection import bisection
from mathlab.numerical.newton_raphson import newton_raphson


def test_bisection_accuracy():
    f = lambda x: x**2 - 2
    root, iterations = bisection(f, 1, 2)

    assert abs(root - math.sqrt(2)) < 1e-8
    assert iterations > 0


def test_newton_raphson_accuracy():
    f = lambda x: x**2 - 2
    df = lambda x: 2*x

    root, iterations = newton_raphson(f, df, 1.5)

    assert abs(root - math.sqrt(2)) < 1e-8
    assert iterations > 0


def test_bisection_invalid_interval():
    f = lambda x: x**2 + 1

    with pytest.raises(ValueError):
        bisection(f, 1, 2)


def test_newton_zero_derivative():
    f = lambda x: x**2 + 1
    df = lambda x: 0

    with pytest.raises(ValueError):
        newton_raphson(f, df, 1)


print("MathLab test suite created successfully.")
