"""Finite integer and rational controls for TRACE-1003 and TRACE-1004.

No native spectral convergence or asymptotic estimate is tested by this script.
"""
from fractions import Fraction


def require(predicate, message):
    if not predicate:
        raise ArithmeticError(message)


def verify_clock(p, n):
    """Integer residue enumeration for small diagnostic clocks."""
    period = 5 * p ** (n - 1)
    horizon = 8 * period
    weights = [0] * period
    for m in range(1 - horizon, horizon):
        weights[m % period] += horizon - abs(m)
    require(min(weights) == max(weights) == 8 * horizon, "triangular residue weights")
    for k in range(1, n + 1):
        modulus = 5 * p ** (k - 1)
        marks = sum(weights[i] for i in range(0, period, modulus))
        labels = (p - 1) * p ** (k - 1)
        require(Fraction(marks * labels, horizon**2) == Fraction(p - 1, 5), "conductor mass")


def convolution_at(x):
    """(B*B)(x) for B=4 on [-1/8,1/8], zero otherwise."""
    radius = Fraction(1, 8)
    width = max(Fraction(0), min(radius, x + radius) - max(-radius, x - radius))
    return 16 * width


def verify_filter():
    center = Fraction(3, 2)
    for i in range(-1024, 1025):
        d = Fraction(i, 2048)
        sqrt_w = 4 * max(Fraction(0), 1 - 4 * abs(d))
        require(convolution_at(d) == sqrt_w, "square root transform")
        require(not (sqrt_w and abs(center + d) <= 1), "Sine2 Fourier overlap")
    moment = 2 * 16 * Fraction(1, 4) * (1 - 1 + Fraction(1, 3))
    require(moment == Fraction(8, 3), "diagonal constant")


if __name__ == "__main__":
    for p, n in [(7, 3), (11, 3), (41, 3)]:
        verify_clock(p, n)
    verify_filter()
    print("Three integer triangular clock controls; 2049 exact filter points; diagonal 8/3")
