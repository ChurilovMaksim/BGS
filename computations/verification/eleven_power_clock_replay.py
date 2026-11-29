#!/usr/bin/env python3
"""Exact small-power arithmetic and rational rounding, not an asymptotic proof."""
from fractions import Fraction as Q
from math import gcd

P = 11


def require(condition: bool, message: object) -> None:
    if not condition:
        raise ArithmeticError(message)


def ring_step(a: int, b: int, modulus: int) -> tuple[int, int]:
    return (3 * a + 4 * b) % modulus, (2 * a + 3 * b) % modulus


def trace_root(size: int, time: int) -> int:
    if time % 12:
        return 1
    root, quotient = P, time // 12
    while root < size and quotient % P == 0:
        root *= P
        quotient //= P
    return root


def verify() -> None:
    require(2 not in {a * a % P for a in range(P)}, "inertness")
    a, b = 1, 0
    for time in range(1, 13):
        a, b = ring_step(a, b, P**2)
        require(((a % P, b % P) == (1, 0)) == (time == 12), ("order", time))
    require((a, b) == (1, 110), "first lift")
    occupied: set[int] = set()
    count = 0
    for exponent in range(1, 5):
        size, period = P**exponent, 12 * P**(exponent - 1)
        occupied = (
            set(range(1, 12))
            if exponent == 1
            else set(range(period)) - {P * i for i in occupied}
        )
        require(len(occupied) == size, ("size", exponent))
        lags = (
            range(period)
            if exponent <= 2
            else sorted(
                {0, 1, 2, period - 1, period - 2, P, P**2, P**3, period // 2}
                | {pow(713, i, period) for i in range(1, 31)}
            )
        )
        for lag in lags:
            lag %= period
            actual = sum((index + lag) % period in occupied for index in occupied)
            expected = int(lag == 0) + sum(
                (P - 1) * P ** (exponent - 1 - depth)
                for depth in range(exponent)
                if lag % P**depth == 0
            )
            require(actual == expected, ("autocorrelation", exponent, lag))
            count += 1
        a, b, total = 1, 0, 0
        for time in range(period):
            actual = gcd(size, gcd(a - 1, b))
            require(actual == trace_root(size, time), ("trace root", exponent, time))
            total += actual**2
            a, b = ring_step(a, b, size)
            count += 1
        require((a, b, total) == (1, 0, size * period), ("return sum", exponent))
    minimum = P**4
    unfolding = Q(3, 1100) + Q(36, 5000) * Q(10, 33) + Q(36, 1210000)
    bare = Q(738002, 10**8) + Q(11, 120) * Q(34, 400) + 2 * Q(34, 100) ** 2 / minimum
    physical = (Q(1233, 10000) + Q(267, 100) * Q(525, 100000)) ** 2
    haar = Q(206229, 10**7) - Q(5, minimum)
    checks = {
        "unfolded displacement": unfolding < Q(1, 200),
        "grid conversion": Q(12, 11) < Q(21, 20) ** 2,
        "bare energy": bare < Q(1233, 10000) ** 2,
        "physical energy": physical < Q(1886, 100000),
        "Haar energy": haar > Q(2028, 100000),
        "strict signed margin": physical - haar < -Q(14, 10000),
        "clipped margin": (-2 * Q(14, 10000) + Q(4, 10**9)) / 25
        < -Q(11199, 10**8),
        "literal finite cutoff": P**301 < 10**316 < P**308,
    }
    for name, result in checks.items():
        require(result, name)
    print(f"{count} exact trace/autocorrelation cases; {len(checks)} rational guards")


if __name__ == "__main__":
    verify()
