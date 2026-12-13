"""Exact finite arithmetic for the sign-blind physical plateau barrier.

Checks integer Fourier numerators, the two phase motifs, and the rational
integral constants. Does not certify the analytic Fourier/limit arguments.
"""
from fractions import Fraction


def require(test, label):
    if not test:
        raise ArithmeticError(label)


coefficients = 0
for n in range(3, 3002, 2):
    midpoint = (3 * n - 1) // 2

    def w_num(m):
        return 16 * max(0, n - 2 * abs(2 * m - 3 * n)) ** 2

    require(w_num(midpoint) + w_num(midpoint + 1) == 32 * (n - 2) ** 2,
            ("central Fourier coefficient", n))
    for j in range(-(n // 4 + 2), n // 4 + 3):
        value = w_num(midpoint + j) + w_num(midpoint + 1 + j)
        reflect = w_num(midpoint - j) + w_num(midpoint + 1 - j)
        require(value >= 0 and value == reflect, ("Fourier positivity/symmetry", n, j))
        coefficients += 1


def motif_stats(motif):
    signed = [((1, 0, -1, 0)[(x - y) % 4]) for x in motif for y in motif]
    return (sum(signed), len(signed),
            sum(max(0, s) for s in signed), sum(max(0, -s) for s in signed))


a = motif_stats((0, 5, 10, 15))
b = motif_stats((0, 5, 8, 13))
require((a, b) == ((0, 16, 4, 4), (8, 16, 8, 0)), "pure cells")
mixed = tuple(Fraction(2 * u + v, 3) for u, v in zip(a, b))
require(mixed == (Fraction(8, 3), 16, Fraction(16, 3), Fraction(8, 3)), "mixed cells")
require(mixed[-1] / mixed[-2] == Fraction(1, 2), "sharp fraction")
r = Fraction(1, 4)
base_int = 32 * (r - 4 * r**2 + Fraction(16, 3) * r**3)
linear_int = 32 * (r**2 / 2 - Fraction(8, 3) * r**3 + 4 * r**4)
require((base_int, linear_int) == (Fraction(8, 3), Fraction(1, 6)), "kernel integrals")
require(16 - (base_int - linear_int) == Fraction(27, 2), "weak-Sine integral")
print(f"PASS odd_dimensions=1500 Fourier_coefficients={coefficients} motif_pairs=32 exact_integrals=3")
