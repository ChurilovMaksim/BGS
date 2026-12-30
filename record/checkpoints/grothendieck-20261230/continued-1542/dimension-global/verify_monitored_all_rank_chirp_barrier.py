#!/usr/bin/env python3
"""Exact small-prime cyclotomic replay for the nonnative all-rank information barrier."""
from fractions import Fraction as F


def require(ok, label):
    if not ok:
        raise ArithmeticError(str(label))


def mulcyc(a, b, p):
    c = [0] * p
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[(i + j) % p] += x * y
    return c


def eqcyclo(a, b):
    d = a[0] - b[0]
    return all(x - y == d for x, y in zip(a, b))


def primitive(p):
    return next(g for g in range(2, p) if len({pow(g, j, p) for j in range(p - 1)}) == p - 1)


I = ((1, 0), (0, 1))


def mul(A, B, p):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % p for j in range(2)) for i in range(2))


def order_mat(S, p):
    C = I
    for r in range(1, 2 * p * (p + 1) + 1):
        C = mul(S, C, p)
        if C == I:
            return r
    raise ArithmeticError('order not found')


def intensity(S, m, p):
    C = I
    for _ in range(m):
        C = mul(S, C, p)
    D = tuple(tuple((C[i][j] - I[i][j]) % p for j in range(2)) for i in range(2))
    if D == ((0, 0), (0, 0)):
        return p * p
    return p if (D[0][0] * D[1][1] - D[0][1] * D[1][0]) % p == 0 else 1


def weight(x):
    return 16 * max(F(0), 1 - 4 * abs(x - F(3, 2))) ** 2


def exact(p, s):
    g = primitive(p)
    lam = pow(g, s, p)
    t = -(lam + pow(lam, -1, p)) % p
    S = ((0, 1), (p - 1, (-t) % p))
    r = (p - 1) // s
    require(lam != pow(lam, -1, p), (p, s, 'split'))
    require(order_mat(S, p) == r, (p, s, 'order'))
    ex = [[(t * pow(2, -1, p) * x * x + x * y) % p for y in range(p)] for x in range(p)]
    # A=sqrt(p) U. Its entries are single cyclotomic monomials.
    A = [[[int(e == ex[x][y]) for e in range(p)] for y in range(p)] for x in range(p)]
    P = A
    tr1 = [sum(A[x][x][e] for x in range(p)) for e in range(p)]
    tr1pow = tr1
    for m in range(1, r + 1):
        tr = [sum(P[x][x][e] for x in range(p)) for e in range(p)]
        norm2 = mulcyc(tr, [tr[(-e) % p] for e in range(p)], p)
        target = [p ** (m + 2 * (m == r))] + [0] * (p - 1)
        require(eqcyclo(norm2, target), (p, s, m, 'intensity'))
        if m < r:
            require(eqcyclo(tr, tr1pow), (p, s, m, 'complex prefix'))
        else:
            zero = [0] * p
            for x in range(p):
                for y in range(p):
                    # Equivalent to (U/Tr U)^r=I exactly; no square root computation.
                    require(eqcyclo(P[x][y], tr1pow if x == y else zero), (p, s, x, y, 'return'))
        if m == r:
            break
        Q = [[[0] * p for y in range(p)] for x in range(p)]
        for y in range(p):
            for k in range(p):
                e = ex[k][y]
                for x in range(p):
                    v = P[x][k]
                    q = Q[x][y]
                    for j in range(p):
                        q[(j + e) % p] += v[j]
        P = Q
        tr1pow = mulcyc(tr1pow, tr1, p)
    # Newton from exact normalized complex prefix + scalar return, independent of determinant formula.
    c = [1]
    for k in range(1, p + 1):
        value = -sum(c[k-j] * (p if j % r == 0 else 1) for j in range(1, k + 1))
        require(value % k == 0, (p, s, k, 'Newton'))
        c.append(value // k)
    det = (-1) ** p * c[-1]
    require(det == (-1) ** (s * (r - 1)), (p, s, 'determinant'))
    # Brute modular intensities and rational canonical integral samples.
    require(all(intensity(S, m, p) == (p*p if m % r == 0 else 1) for m in range(1, 2*p)), (p, s, 'modular band'))
    v = sum(weight(F(m, p)) * intensity(S, m, p) / p**2 for m in range(1, 2*p))
    print(f'p={p}, s={s}, g={g}, t={t}, r={r}, determinant={det}, V={v}: exact cyclotomic prefix+return+Newton determinant PASS')


def main():
    for p, s in [(7,1),(7,2),(13,1),(13,3),(19,1),(19,3),(31,1),(31,3)]:
        exact(p, s)
    p = 7
    s = 3
    lam = pow(primitive(p), s, p)
    t = -(lam + pow(lam, -1, p)) % p
    S = ((0,1),(p-1,(-t)%p))
    require(lam == pow(lam,-1,p) and order_mat(S,p) == 14 and intensity(S,2,p) == 7, 'p7 repeated-root negative control')
    print('p=7, s=3: repeated-root negative control PASS (order 14, intensity at m=2 equals 7)')


if __name__ == '__main__':
    main()
