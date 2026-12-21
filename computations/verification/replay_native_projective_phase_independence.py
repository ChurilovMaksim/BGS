"""Exact low-depth injectivity checks for the TRACE-1005 discriminant residue."""
from collections import defaultdict

FACTORS = (
    (1, 1, 1, 4, 4, 1, 2, 4, 0, 4, 3, 4, 0, 4, 2, 1, 4, 4, 1, 1, 1),
    (1, 0, 0, 2, 0, 3, 3, 3, 1, 0, 2, 0, 1, 3, 3, 3, 0, 2, 0, 0, 1),
)


def check(test, why):
    if not test:
        raise ArithmeticError(why)


def vanishes(poly, modulus):
    coefficients = poly[:]
    for j in range(40, 19, -1):
        lead = coefficients[j] % 5
        if lead:
            for i, c in enumerate(modulus):
                coefficients[i+j-20] -= lead*c
    return all(x % 5 == 0 for x in coefficients[:20])


def main():
    a, b = FACTORS
    product = [sum(a[j]*b[i-j] for j in range(21) if 0 <= i-j <= 20) % 5
               for i in range(41)]
    check(product == [1]*41, "factorization of Phi_41")
    check(next(k for k in range(1, 41) if pow(5, k, 41) == 1) == 20
          and pow(5, 20, 1681) == 288, "order lifting")
    cross = defaultdict(int)
    # Numerator coefficients include -16 reduced modulo 5.
    for i, a_i in [(56, 1), (57, 4)]:
        for j in range(5):
            for k, b_k in enumerate([1, 4, 1, 4, 1]):
                e = 28*j + 4*k
                cross[i, e] += a_i*b_k
                cross[e, i] -= a_i*b_k
    terms = [(i, j, c % 5) for (i, j), c in cross.items() if c % 5]
    check(len(terms) == 98, "cross-polynomial support")
    for n in (1, 2, 3):
        h = 41**(n-1)
        fact_checks = [0, 0]
        for q in range(2, 41*h):
            bins = defaultdict(list)
            for i, j, c in terms:
                power, residue = divmod(i + q*j, h)
                bins[residue].append((power % 41, c))
            if any(len(x) == 1 for x in bins.values()):
                continue
            buckets = []
            for group in bins.values():
                poly = [0]*41
                for index, coefficient in group:
                    poly[index] += coefficient
                buckets.append(poly)
            for index, modulus in enumerate(FACTORS):
                fact_checks[index] += 1
                check(not all(vanishes(poly, modulus) for poly in buckets),
                      ("residue collision", n, q, index))
        print(n, 41*h-2, tuple(fact_checks))


if __name__ == "__main__":
    main()
