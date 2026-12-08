"""Finite exact checks for switched cyclic geometry; not a spectral proof."""

if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction
from itertools import permutations
from math import comb, factorial
from random import Random


def successor(order):
    result = [None] * len(order)
    for a, b in zip(order, order[1:] + order[:1]):
        result[a] = b
    return result


def qualifies(order):
    k = len(order)
    beta = successor(order)
    x = 0
    for step in range(1, k + 1):
        x = beta[(x - 1) % k]
        if x == 0:
            return step == k
    raise AssertionError("finite permutation did not return")


def positions(order, lengths, gaps, start):
    m = sum(lengths) + sum(gaps)
    clocks = [None] * len(order)
    cur = start
    for i, g in zip(order, gaps):
        clocks[i] = cur
        cur = (cur + lengths[i] + g) % m
    assert cur == start
    return clocks


def distribute(total, n):
    return [total // n + (j < total % n) for j in range(n)]


def schedule(m, k, is_long):
    if is_long:
        lengths = [(m + 31) // 32] + [m // (4 * (k - 1))] * (k - 1)
        gaps = [0] * (k - 1) + [m - sum(lengths)]
        protected = list(range(1, k - 1))
    else:
        lengths = [m // (4 * k)] * k
        ends = list(range(2, k, 2))
        gaps = [0] * k
        for end, gap in zip(ends, distribute(m - sum(lengths), len(ends))):
            gaps[end] = gap
        protected = [0, 1] + list(range(3, k - 1, 2))
    return lengths, gaps, protected


def main():
    beta_tests = 0
    orders = {}
    for k in range(3, 10, 2):
        orders[k] = []
        for tail in permutations(range(1, k)):
            order = (0,) + tail
            beta_tests += 1
            if qualifies(order):
                beta = successor(order)
                assert all(beta[i] != (i + 1) % k for i in range(k))
                orders[k].append(order)
        assert len(orders[k]) == 2 * factorial(k - 1) // (k + 1)
    for k in range(3, 52):
        hook_sum = sum(Fraction((-1) ** j, comb(k - 1, j)) for j in range(k))
        assert hook_sum == (Fraction(2 * k, k + 1) if k % 2 else 0)

    rng = Random(20261208)
    layouts = 0
    starts = 0
    for _ in range(640):
        k = rng.choice(list(orders))
        m = rng.randint(8 * k, 96 * k)
        for is_long in (False, True):
            lengths, gaps, edges = schedule(m, k, is_long)
            source = positions(tuple(range(k)), lengths, gaps, 0)
            total = sum(gaps)
            bars = sorted(rng.sample(range(total + k - 1), k - 1))
            tgaps = [b - a - 1 for a, b in zip([-1] + bars, bars + [total + k - 1])]
            assert sum(tgaps) == total
            mode = rng.choice(orders[k])
            target = positions(mode, lengths, tgaps, rng.randrange(m))
            lag = [(b - a) % m for a, b in zip(source, target)]
            assert all(lag[i] != lag[i + 1] for i in edges)
            shorts = range(1 if is_long else 0, k)
            assert all(sum(lag[i] == j for i in shorts) <= (k + 1) // 2
                       for j in set(lag))
            limit = (8 * m + k - 1) // k
            if not is_long and limit <= m:
                for start in range(m):
                    assert any((source[i] - start) % m + lengths[i] + lengths[i + 1] <= limit
                               for i in edges)
                    starts += 1
            layouts += 1

    # Rational certificates for the positive margins, without a logarithm call.
    # log 2 < 7/10, log(437/320)=log(1.365625)>5/17.
    assert sum(Fraction(7, 10) ** j / factorial(j) for j in range(4)) > 2
    x = Fraction(117, 320)
    assert x - x*x/2 + x*x*x/3 - x*x*x*x/4 > Fraction(5, 17)
    assert Fraction(97, 100) / (8 * Fraction(17, 100)) > Fraction(7, 10)
    print(f"PASS: {beta_tests} cyclic orders, 49 hook sums, {layouts} layouts, "
          f"{starts} cyclic run starts, and rational exponent margins.")


if __name__ == "__main__":
    main()
