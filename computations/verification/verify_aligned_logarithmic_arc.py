#!/usr/bin/env python3
"""Exact finite replay for the aligned logarithmic common-arc identities.

Uses Gaussian integers and rational coefficients, not floating-point matrix
comparisons. This checks the finite transfer identities and once-counting,
not the analytic Heisenberg limits.
"""

from fractions import Fraction
from itertools import product

ZERO = (0, 0)
ONE = (1, 0)
N = 2
DIM = N**2
U = [[(3, 0), (0, 4)], [(0, 4), (3, 0)]]  # The unitary is U/5.


def require_equal(actual, expected, label):
    if actual != expected:
        raise ValueError(f"{label}: expected {expected!r}, received {actual!r}")


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def mul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def conj(x):
    return (x[0], -x[1])


def scale(n, x):
    return (n * x[0], n * x[1])


def gsum(values):
    out = ZERO
    for x in values:
        out = add(out, x)
    return out


def matmul(a, b):
    return [
        [gsum(mul(a[i][k], b[k][j]) for k in range(len(b)))
         for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def adj(a):
    return [[conj(a[i][j]) for i in range(len(a))] for j in range(len(a[0]))]


def eye(n):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def zeros(n):
    return [[ZERO for _ in range(n)] for _ in range(n)]


def powers(a, m):
    out = [eye(len(a))]
    for _ in range(m):
        out.append(matmul(out[-1], a))
    return out


def trace(a):
    return gsum(a[i][i] for i in range(len(a)))


def sum_matrices(values, n):
    out = zeros(n)
    for matrix in values:
        out = [[add(x, y) for x, y in zip(r, s)] for r, s in zip(out, matrix)]
    return out


STATES = list(product(range(N), repeat=2))
W = [[mul(U[a][c], conj(U[b][d])) for c, d in STATES] for a, b in STATES]
D_INDICES = [i for i, (a, b) in enumerate(STATES) if a == b]
Q_INDICES = [i for i, (a, b) in enumerate(STATES) if a != b]


def block(a, rows, cols):
    return [[a[i][j] for j in cols] for i in rows]


def masked(flags):
    """Matrix W times the tests (or absence of tests) of both colors."""
    return [
        [value
         if (flags[0] is None or flags[0] == (c == d))
         and (flags[1] is None or flags[1] == (a == d))
         else ZERO
         for (c, d), value in zip(STATES, row)]
        for (a, _b), row in zip(STATES, W)
    ]


def verify_projectors():
    # Numerator of the isometry V with columns U* e_j tensor e_j.
    v = [[conj(U[j][a]) if b == j else ZERO for j in range(N)]
         for a, b in STATES]
    require_equal(matmul(adj(v), v), [[scale(25, x) for x in r] for r in eye(N)],
                  "shifted isometry")
    d_tilde = matmul(v, adj(v))
    wd_tilde = matmul(W, d_tilde)
    require_equal(wd_tilde, [[scale(25, x) for x in r] for r in masked((None, True))],
                  "shifted equality insertion")
    tw = matmul(matmul(adj(v), W), v)
    require_equal(tw, [[scale(25, mul(z, conj(z))) for z in r] for r in U],
                  "compression to P")
    for flag0, flag1 in product([None, False, True], repeat=2):
        x = W if flag1 is None else masked((None, flag1))
        expected = [[v0 if flag0 is None or flag0 == (c == d) else ZERO
                     for v0, (c, d) in zip(row, STATES)] for row in x]
        require_equal(masked((flag0, flag1)), expected,
                      f"ordered simultaneous masks {flag0!r}, {flag1!r}")


def weights(m):
    """Numerators of path amplitudes, with common denominator 5**m."""
    for x in product(range(N), repeat=m):
        amp = ONE
        for i, a in enumerate(x):
            amp = mul(amp, U[a][x[(i+1) % m]])
        yield x, amp


def anchors(pattern, length):
    m = len(pattern)
    return [i for i in range(m) if not pattern[(i-1) % m]
            and all(pattern[(i+j) % m] for j in range(length))]


def direct(m, length):
    first, both, avoid = ZERO, ZERO, ZERO
    paths = list(weights(m))
    for x, ax in paths:
        for y, ay in paths:
            f0 = [x[(i+1) % m] == y[(i+1) % m] for i in range(m)]
            f1 = [x[i] == y[(i+1) % m] for i in range(m)]
            z = mul(ax, conj(ay))
            has0, has1 = bool(anchors(f0, length)), bool(anchors(f1, length))
            if has0:
                first = add(first, z)
            if has0 or has1:
                both = add(both, z)
            if not all(f0) and not has0:
                avoid = add(avoid, z)
    return first, both, avoid


def inclusion_exclusion(m, length):
    events = list(product(range(2), range(m)))
    transfers = {flags: masked(flags)
                 for flags in product([None, False, True], repeat=2)}
    out = ZERO
    checked = 0
    for selected in product([False, True], repeat=len(events)):
        count = sum(selected)
        if count == 0:
            continue
        flags = [[None, None] for _ in range(m)]
        valid = True
        for use, (colour, i) in zip(selected, events):
            if not use:
                continue
            for j, flag in [((i-1) % m, False)] + [
                    ((i+d) % m, True) for d in range(length)]:
                if flags[j][colour] not in [None, flag]:
                    valid = False
                    break
                flags[j][colour] = flag
            if not valid:
                break
        if not valid:
            continue
        a = eye(DIM)
        for row in flags:
            a = matmul(a, transfers[tuple(row)])
        out = add(out, scale((-1)**(count+1), trace(a)))
        checked += 1
    return out, checked


def automaton(m, length):
    # Full D, not D-vv*: valid tested cycles include a Q, so v cancels.
    lanes = [Q_INDICES] + [D_INDICES] * (length-1)
    offsets, n = [], 0
    for lane in lanes:
        offsets.append(n)
        n += len(lane)
    t = zeros(n)
    for j, lane in enumerate(lanes):
        for next_j in [0] + ([j+1] if j+1 < length else []):
            for i, a in enumerate(lanes[next_j]):
                for k, b in enumerate(lane):
                    t[offsets[next_j]+i][offsets[j]+k] = W[a][b]
    return trace(powers(t, m)[m])


def renewal_coefficient(m, length):
    """Return m [z^m] log det(I+E), rescaled by 25**m."""
    a = block(W, D_INDICES, D_INDICES)
    b = block(W, D_INDICES, Q_INDICES)
    c = block(W, Q_INDICES, D_INDICES)
    ap, wp = powers(a, m), powers(W, m)
    n = len(Q_INDICES)
    e = [zeros(n) for _ in range(m+1)]
    for d in range(length+1, m+1):
        values = []
        for j in range(d-length):
            k = d-length-1-j
            prefix = block(wp[j], Q_INDICES, Q_INDICES)
            values.append(matmul(matmul(matmul(prefix, c), ap[length-1+k]), b))
        e[d] = sum_matrices(values, n)
    out = ZERO
    coefficient = [eye(n)] + [zeros(n) for _ in range(m)]
    for h in range(1, m//(length+1)+1):
        coefficient = [
            sum_matrices((matmul(coefficient[j], e[d-j])
                          for j in range(d+1)), n)
            for d in range(m+1)
        ]
        out = add(out, scale(Fraction(m*(-1)**(h+1), h), trace(coefficient[m])))
    return out


def main():
    verify_projectors()
    checks = 0
    for m, length in [(5, 2), (6, 2), (6, 3), (7, 2)]:
        first, both, avoid = direct(m, length)
        require_equal(automaton(m, length), avoid, f"memory trace, m={m}, L={length}")
        require_equal(renewal_coefficient(m, length), first,
                      f"renewal coefficient, m={m}, L={length}")
        got, count = inclusion_exclusion(m, length)
        require_equal(got, both, f"two-color union, m={m}, L={length}")
        checks += count
        print(f"m={m}, L={length}: renewal, memory trace and two-color union exact;"
              f" {count} compatible nonempty selections")
    print(f"PASS: exact Gaussian integer/rational projector tests and {checks} intersections.")


if __name__ == "__main__":
    main()
