"""Exact size and rational guards for the dyadic Weyl return envelope."""
from fractions import Fraction as F
from math import isqrt, prod


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def main():
    cap = 5 * 10**49
    primes = [
        p for p in range(3, 132, 2)
        if all(p % j for j in range(3, isqrt(p) + 1, 2))
    ]
    smallest_product = prod(primes[:30])
    require(len(primes) == 31, "thirty-one odd primes")
    require(smallest_product <= cap < smallest_product * primes[30],
            "maximum number of odd prime factors")
    require(prod(F(p + 1, p) for p in primes[:30]) < F(18, 5),
            "norm kernel product")
    require(3**107 > 10**51 >= cap, "maximum exponent")
    require(3 * 2**170 > 4 * 10**51, "return depth")
    states = 0
    best = 0

    def visit(index, max_exponent, size, divisors):
        nonlocal states, best
        states += 1
        best = max(best, divisors)
        if index == 30:
            return
        p = primes[index]
        for a in range(1, max_exponent + 1):
            if size > cap // p:
                break
            size *= p
            visit(index + 1, a, size, divisors * (a + 1))

    visit(0, 106, 1, 1)
    require(states == 4_547_156 and best == 4_076_863_488 < 64_000**2,
            "odd divisor maximum")
    C = F(69, 50)
    require(163 + F(4, 3) < 13**2, "square-root bound")
    require(F(10**153, 10**160) < F(1, 3000**2), "linear square bound")
    require(C * 4 / 3000 < F(2, 1000), "linear return")
    common = 24 * C**2 * 13 * 170
    require(common * F(18, 5) * 64_000 * F(cap**3, 10**160)
            < F(292, 1000), "all-odd quadratic return")
    require(common * F(4, 3) * 11 * F(1, 10**7)
            < F(149, 1000), "prime-power quadratic return")
    L = 100_000
    require(F(9, 100)**2 * L / 12 > 67 and F(L, 6) > 67,
            "reference Chernoff exponents")
    require((1 + 4 * (4000 * L + 1)) * 10**8 < 2**67,
            "reference grid tail")
    require(F(1, L) < F(39, 10_000)**2, "reference deficit")
    require(F(1, 10) + F(2, 10**8) + F(39, 10_000) < F(104, 1000),
            "reference expectation")
    require(1 - F(294, 1000)**2 / 2 - F(104, 1000) > F(852, 1000),
            "all-odd witness gap")
    require(1 - F(151, 1000)**2 / 2 - F(104, 1000) > F(884, 1000),
            "prime-power witness gap")
    print(f"PASS {states:,} ordered exponent vectors; max d(N)={best:,}")
    print("PASS exact rational return and bounded-witness guards")


if __name__ == "__main__":
    main()
