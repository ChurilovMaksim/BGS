"""Exact controls for physical-clock occupation Parseval, not a native spectrum run."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import prod

# P labels 0,1. Q label 2 supplies the unit delay of row 1 in the return.
V5 = ((3, 4, 0), (0, 0, 5), (4, -3, 0))
F5 = ((3, 4), (4, -3))


def need(condition, reason):
    if not condition:
        raise ArithmeticError(reason)


def close(word):
    return zip(word, word[1:] + word[:1])


def main():
    need(all(sum(V5[i][a] * V5[j][a] for a in range(3)) == 25 * (i == j)
             for i in range(3) for j in range(3)), "unitary dilation")
    exact = defaultdict(Fraction)
    equal = defaultdict(Fraction)
    port_count = 0
    for k in range(1, 11):
        for word in product(range(2), repeat=k):
            m = k + sum(word)
            if m > 10:
                continue
            port_count += 1
            r = (k - sum(word), sum(word))
            a = Fraction(prod(F5[x][y] for x, y in close(word)), 5**k)
            c = Fraction(m, k) * a
            exact[m, r] += c
            edges = tuple(sorted(Counter(close(word)).items()))
            key = m, r, edges
            equal[key] += c

    full = defaultdict(Fraction)
    for m in range(1, 11):
        for word in product(range(3), repeat=m):
            c = prod(V5[x][y] for x, y in close(word))
            if c:
                full[m, (word.count(0), word.count(1))] += Fraction(c, 5**m)
    keys = set(exact) | set(full)
    for key in keys:
        need(exact.get(key, 0) == full.get(key, 0), f"rooted port clock: {key}")
    negatives = []
    for m in range(1, 11):
        H = sum(c*c for (j, _), c in exact.items() if j == m)
        G = sum(c*c for (j, _, _), c in equal.items() if j == m)
        if H - G < 0:
            negatives.append(m)
    need(port_count == 231 and len(keys) == 35, "finite coverage")
    need(negatives == [6, 7, 8, 9, 10], "negative unequal-edge residual")
    print(f"physical clock: {port_count} port words; {len(keys)} exact occupation identities")
    print("negative unequal-edge residual clocks:", *negatives)
    print("Finite rational delay-line control only; no native spectral run.")


if __name__ == "__main__":
    main()
