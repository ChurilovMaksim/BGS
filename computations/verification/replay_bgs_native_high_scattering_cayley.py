#!/usr/bin/env python3
"""Exact finite rational controls for Schur scattering, Cayley compression and the clock weight.

No BGS propagator or high scattering spectrum is computed. The matrices below
are deterministic rational orthogonal controls; the theorem's Weyl bounds and
its large-N arguments are analytic.
"""
from fractions import Fraction as F

ZERO, ONE = F(0), F(1)


def require(condition, name):
    if not condition:
        raise ValueError("failed exact control: " + name)


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def tr(a):
    return [list(row) for row in zip(*a)]


def add(a, b):
    return [[x + y for x, y in zip(row, other)] for row, other in zip(a, b)]


def scale(c, a):
    return [[c * x for x in row] for row in a]


def sub(a, b):
    return add(a, scale(-1, b))


def mul(a, b):
    bt = tr(b)
    return [[sum((x * y for x, y in zip(row, col)), ZERO)
             for col in bt] for row in a]


def part(a, rr, cc):
    return [[a[i][j] for j in cc] for i in rr]


def gauss(a, inverse=False):
    n = len(a)
    matrix = [row[:] for row in a]
    if inverse:
        matrix = [row + right for row, right in zip(matrix, eye(n))]
    det = ONE
    for j in range(n):
        pivot = next((k for k in range(j, n) if matrix[k][j]), None)
        if pivot is None:
            if inverse:
                raise ValueError("singular rational matrix")
            return ZERO
        if pivot != j:
            matrix[j], matrix[pivot] = matrix[pivot], matrix[j]
            det = -det
        pivot_value = matrix[j][j]
        det *= pivot_value
        matrix[j] = [x / pivot_value for x in matrix[j]]
        for k in range(n) if inverse else range(j + 1, n):
            if k != j and matrix[k][j]:
                m = matrix[k][j]
                matrix[k] = [x - m*y for x, y in zip(matrix[k], matrix[j])]
    return [row[n:] for row in matrix] if inverse else det


def inv(a):
    return gauss(a, inverse=True)


def proj_columns(v):
    return mul(mul(v, inv(mul(tr(v), v))), tr(v))


def givens(n, i, j, t):
    c, s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    g = eye(n)
    g[i][i], g[i][j], g[j][i], g[j][j] = c, -s, s, c
    return g


def inertia(a):
    """(negative, zero, positive) by exact symmetric congruences."""
    counts = [0, 0, 0]
    s = [row[:] for row in a]
    while s:
        n = len(s)
        j = next((i for i in range(n) if s[i][i]), None)
        if j is not None:
            lead = [j]
            counts[0 if s[j][j] < 0 else 2] += 1
        else:
            pair = next(((i, j) for i in range(n) for j in range(i)
                         if s[i][j]), None)
            if pair is None:
                counts[1] += n
                break
            lead = list(pair)
            counts[0] += 1
            counts[2] += 1
        rest = [k for k in range(n) if k not in lead]
        x = part(s, rest, lead)
        s = sub(part(s, rest, rest),
                mul(mul(x, inv(part(s, lead, lead))), tr(x))) if rest else []
    return counts


def imag_hermitian_inertia(skew, shift):
    """Double-real form of i*skew − shift*I."""
    b = scale(-shift, eye(len(skew)))
    matrix = [row + rr for row, rr in zip(b, scale(-1, skew))]
    matrix += [row + rr for row, rr in zip(skew, b)]
    values = inertia(matrix)
    require(all(k % 2 == 0 for k in values), "realification inertia parity")
    return [k // 2 for k in values]


def make_q(n, zeros, seed):
    rotation = eye(n)
    for j in range(zeros, n, 2):
        rotation = mul(rotation, givens(n, j, j+1, F(j+seed+1, j+seed+4)))
    s = eye(n)
    for k in range(2*n+seed):
        i = (k+seed) % n
        j = (i+1+(k % (n-1))) % n
        s = mul(s, givens(n, i, j, F(1+k%3, 3+k%5)))
    q = mul(mul(s, rotation), tr(s))
    v = part(s, range(n), range(zeros))
    return q, v


def test_case(q, v, lp, label):
    n = len(q)
    hp = [i for i in range(n) if i not in lp]
    a, b, c, d = part(q, lp, lp), part(q, hp, lp), part(q, lp, hp), part(q, hp, hp)
    ip, ih = eye(len(lp)), eye(len(hp))
    r1 = inv(sub(ip, a))
    y = mul(r1, c)
    xi = add(d, mul(b, y))
    require(mul(tr(q), q) == eye(n), label + ": Q orthogonal")
    require(mul(tr(xi), xi) == ih, label + ": Xi orthogonal")
    phasehigh = part(v, hp, range(len(v[0])))
    ziv = proj_columns(phasehigh)
    zq = proj_columns(v)
    cc = sub(ih, ziv)
    cfull = sub(eye(n), zq)
    require(mul(xi, phasehigh) == phasehigh, label + ": high kernel")
    require(mul(y, phasehigh) == part(v, lp, range(len(v[0]))),
            label + ": exact kernel lift")
    gq = sub(inv(add(sub(eye(n), q), zq)), zq)
    gx = sub(inv(add(sub(ih, xi), ziv)), ziv)
    require(mul(mul(cc, part(gq, hp, hp)), cc) == gx,
            label + ": restricted inverse compression")
    skq, skx = sub(scale(2, gq), cfull), sub(scale(2, gx), cc)
    require(tr(skq) == scale(-1, skq) and tr(skx) == scale(-1, skx),
            label + ": real Cayley skew form")
    require(add(r1, sub(tr(r1), ip)) == mul(y, tr(y)), label + ": low delay")
    for z in (ZERO, F(1, 5), F(2, 3), F(-1, 2)):
        iq, ix = sub(eye(n), scale(z, q)), sub(ih, scale(z, xi))
        s = mul(sub(ip, scale(z, a)), r1)
        m = scale(z*(1-z), mul(inv(ix), xi))
        t = add(s, mul(mul(y, m), tr(y)))
        require(gauss(iq) == gauss(sub(ip, a))*gauss(ix)*gauss(t),
                label + ": Schur determinant ratio")
        require(inv(t) == part(mul(sub(eye(n), q), inv(iq)), lp, lp),
                label + ": Woodbury compression")
    for shift in (F(-7), F(-2), F(-1, 3), F(1, 3), F(2), F(7)):
        vq = imag_hermitian_inertia(skq, shift)
        vx = imag_hermitian_inertia(skx, shift)
        tail = 0 if shift < 0 else 2
        require(0 <= vq[tail]-vx[tail] <= len(lp), label + ": half-arc inertia")
    return 1


def main():
    params = ((5, 1, 1, (0,)), (6, 2, 2, (1, 4)),
              (7, 1, 3, (0, 3, 5)), (8, 2, 4, (1, 6)),
              (8, 4, 5, (3, 5)), (9, 1, 6, (0, 3, 7)))
    cases = 0
    for i, (n, zeros, seed, lp) in enumerate(params):
        cases += test_case(*make_q(n, zeros, seed), lp, f"case {i}")
    clocks = 0
    for n in (*range(1, 83, 2), 41**2):
        total = sum((16*max(ZERO, ONE-4*abs(F(m, n)-F(3, 2)))**2
                     for m in range(n, 2*n+1)), ZERO)/n
        sign = 1 if n % 4 == 1 else -1
        expected = F(8, 3)*(1-F(4*n-3*sign, n**3))
        require(total == expected, f"canonical clock normalization N={n}")
        clocks += 1
    print(f"high-scattering replay: {cases} rational unitary controls, "
          f"{4*cases} determinant/inverse comparisons, "
          f"{6*cases} half-arc inertia comparisons, {clocks} clock sums PASS")
    print("Scope: finite exact algebra/clock sums only; no native spectrum or fixed-map limit.")


if __name__ == "__main__":
    main()
