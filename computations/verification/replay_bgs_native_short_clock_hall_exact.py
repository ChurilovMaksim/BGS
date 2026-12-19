"""Finite clock-split and exact labeled-flow quotient controls."""
from collections import Counter
from itertools import permutations
from math import factorial, prod


def require(condition):
    if not condition:
        raise ArithmeticError("short-clock Hall replay")


def main():
    schedules = 0
    for m in range(22, 400):
        for ell in range(2, 19):
            p = (2*m+ell)//(2*ell+1)
            rem = m-p*ell
            if rem < 0 or rem > p:
                continue
            sizes = [ell+1]*rem+[ell]*(p-rem)
            require(sum(sizes) == m and abs(2*rem-p) <= ell+1)
            schedules += 1
    flows = 0
    for x, y in (((0, 0, 0, 1, 1, 2), (0, 0, 1, 1, 2, 2)),
                 ((0, 0, 1, 2, 2, 2, 3), (0, 1, 1, 2, 2, 3, 3)),
                 ((0, 0, 0, 0, 0), (0, 0, 0, 0, 0))):
        counts = Counter()
        for perm in permutations(range(len(y))):
            entries = tuple((x[j], y[k]) for j, k in enumerate(perm))
            if all(abs(a-b) <= 1 for a, b in entries):
                counts[tuple(sorted(Counter(entries).items()))] += 1
        require(bool(counts))
        rows_cols = prod(factorial(n) for n in Counter(x).values())*prod(factorial(n) for n in Counter(y).values())
        for flow, val in sorted(counts.items()):
            require(val*prod(factorial(n) for _, n in flow) == rows_cols)
            flows += 1
    print(f"Exact two-length clock splits: {schedules}")
    print(f"Labeled midpoint-flow factorial quotients: {flows}")


if __name__ == "__main__":
    main()
