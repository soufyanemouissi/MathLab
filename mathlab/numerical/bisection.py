
"""
MathLab - Numerical Analysis
Bisection Method
Author: Soufyane MOUISSI
Version: 0.1.0
"""

def bisection(f, a, b, tol=1e-8, max_iter=100):

    if a >= b:
        raise ValueError("a must be smaller than b")

    if tol <= 0 or max_iter <= 0:
        raise ValueError("Tolerance and max_iter must be positive")

    fa = f(a)
    fb = f(b)

    if fa == 0:
        return a, 0

    if fb == 0:
        return b, 0

    if fa * fb > 0:
        raise ValueError("f(a) and f(b) must have opposite signs")

    for iteration in range(1, max_iter + 1):

        c = (a + b) / 2
        fc = f(c)

        if abs(fc) < tol or (b - a) / 2 < tol:
            return c, iteration

        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc

    raise RuntimeError("Maximum iterations reached")
