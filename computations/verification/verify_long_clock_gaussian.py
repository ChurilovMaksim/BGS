"""Finite exact arithmetic checks for the block and interpolation estimates."""
from fractions import Fraction as Q
from math import factorial


def require(condition):
    if not condition:
        raise ArithmeticError("finite long-clock guard failed")


block_checks = 0
for h in range(1, 45):
    for m in range(h, 401):
        p = (m + h - 1) // h
        r = m - (p - 1) * h
        require(0 < r <= h and p * h <= 2 * m)
        require((p - 1) * h * h + r * r <= h * m)
        block_checks += 2

interp_checks = 0
for k in range(2, 13):
    for u in (-5, -2, 1, 3):
        for ell in (Q(1), Q(1, 16), Q(1, 81)):
            for mode in range(3):
                # Alternating extremal points of middle thirds, or midpoints.
                offsets = lambda j: Q(1, 2) if mode == 0 else Q(1 + ((j + mode) % 2), 3)
                nodes = [u - ell / 2 + ell * (j + offsets(j)) / k for j in range(k)]
                weights = []
                for i, x in enumerate(nodes):
                    weight = Q(1)
                    for j, y in enumerate(nodes):
                        if i != j:
                            require(abs(x - y) * 3 * k >= 2 * ell * abs(i - j))
                            weight *= -y / (x - y)
                            interp_checks += 1
                    weights.append(weight)
                for power in range(k):
                    require(sum(w * x ** power for x, w in zip(nodes, weights)) == (power == 0))
                    interp_checks += 1
                b = abs(u) + 1
                require(sum(map(abs, weights)) <= (3 * k * b / ell) ** (k - 1) / factorial(k - 1))
                interp_checks += 1

print(f"long-clock Gaussian: {block_checks} exact block comparisons; {interp_checks} exact interpolation comparisons")
