"""Exact check of the odd-lattice sign under inverse closed-orbit traversal."""
from fractions import Fraction


def mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def wedge(z, w):
    return z[0] * w[1] - z[1] * w[0]


def main():
    a_matrix = ((1, 0), (0, 1))
    s = ((3, 4), (2, 3))
    tests = nontrivial_signs = 0
    for _ in range(1, 25):
        a_matrix = mul(a_matrix, s)
        (a, b), (c, d) = a_matrix
        det = 2 - a - d
        for nq in range(-9, 10):
            for np in range(-9, 10):
                n = (nq, np)
                z = (Fraction((d - 1) * nq - b * np, det),
                     Fraction(-c * nq + (a - 1) * np, det))
                inverse_n = (b * np - d * nq, c * nq - a * np)
                iq, ip = inverse_n
                inverse = (-wedge(z, inverse_n) + iq * ip) / 2
                forward = (wedge(z, n) - nq * np) / 2
                if (inverse - forward).denominator != 1:
                    raise ArithmeticError((a_matrix, n, z))
                tests += 1
                nontrivial_signs += (iq * ip) % 2
    print(f"PASS {tests} exact orientation comparisons; "
          f"{nontrivial_signs} nontrivial lattice signs")


if __name__ == "__main__":
    main()
