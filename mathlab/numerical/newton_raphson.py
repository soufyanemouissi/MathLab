
"""
MathLab - Numerical Analysis
Newton-Raphson Method
Author: Soufyane MOUISSI
Version: 0.1.0
"""

def newton_raphson(f, df, x0, tol=1e-10, max_iter=100):

    if tol <= 0 or max_iter <= 0:
        raise ValueError("Tolerance and max_iter must be positive")

    x = float(x0)

    for iteration in range(1, max_iter + 1):

        derivative = df(x)

        if abs(derivative) < 1e-14:
            raise ValueError("Derivative is too close to zero")

        x_new = x - f(x) / derivative

        if abs(x_new - x) < tol:
            return x_new, iteration

        x = x_new

    raise RuntimeError("Maximum iterations reached")
