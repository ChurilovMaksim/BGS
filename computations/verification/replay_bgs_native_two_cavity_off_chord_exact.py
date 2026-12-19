"""Exact algebraic control for the two-cavity chord identity, not a spectral run."""

from fractions import Fraction


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def eye(d):
    return [[Fraction(i == j) for j in range(d)] for i in range(d)]


def matmul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def minus(a, b):
    return [[x - y for x, y in zip(ai, bi)] for ai, bi in zip(a, b)]


def mul(s, a):
    return [[s * x for x in row] for row in a]


def block(a, rows, cols):
    return [[a[i][j] for j in cols] for i in rows]


def invert(a):
    d = len(a)
    rows = [r[:] + s for r, s in zip(a, eye(d))]
    for j in range(d):
        i = next(i for i in range(j, d) if rows[i][j])
        rows[i], rows[j] = rows[j], rows[i]
        rows[j] = [x / rows[j][j] for x in rows[j]]
        for k in range(d):
            if k != j:
                pivot = rows[k][j]
                rows[k] = [x - pivot * y for x, y in zip(rows[k], rows[j])]
    return [r[d:] for r in rows]


def kron(a, b):
    n = len(a)
    return [[a[i // n][j // n] * b[i % n][j % n] for j in range(n*n)]
            for i in range(n*n)]


def sq(a):
    return sum(x*x for row in a for x in row)


def main():
    n = 5
    v = [1, 2, 1, 2, 3]
    norm2 = sum(x*x for x in v)
    u = [[Fraction(i == j) - Fraction(2*v[i]*v[j], norm2) for j in range(n)]
         for i in range(n)]
    require(matmul(u, u) == eye(n), "exact orthogonal reference")
    # Two distinct cavities, second with an additional left-row phase -1.
    b = [[u[i][j] if i != 0 and j != 0 else Fraction(0)
          for j in range(n)] for i in range(n)]
    c = [[(-1 if i == 3 else 1)*u[i][j] if i != 2 and j != 2 else Fraction(0)
          for j in range(n)] for i in range(n)]
    t = kron(b, c)
    ids = [[((j+a) % n)*n+j for j in range(n)] for a in range(n)]
    iz = minus(eye(n*n), mul(Fraction(3, 5), t))
    rz = invert(iz)
    positive_feedback = 0
    for p in ids:
        q = [i for i in range(n*n) if i not in p]
        schur = minus(block(iz, p, p),
                      matmul(matmul(block(iz, p, q), invert(block(iz, q, q))),
                             block(iz, q, p)))
        require(block(rz, p, p) == invert(schur), "exact Schur identity")
        positive_feedback += block(rz, p, p) != invert(block(iz, p, p))
    require(positive_feedback == n, "toy has nonzero off-chord feedback")
    tx, bx, cx, ux = eye(n*n), eye(n), eye(n), eye(n)
    for m in range(1, 9):
        tx, bx, cx, ux = matmul(tx, t), matmul(bx, b), matmul(cx, c), matmul(ux, u)
        direct = sum(sq(block(tx, p, p)) for p in ids)
        off_b = [sum(bx[x][(x-d) % n]**2 for x in range(n)) for d in range(n)]
        off_c = [sum(cx[x][(x-d) % n]**2 for x in range(n)) for d in range(n)]
        require(direct == sum(x*y for x,y in zip(off_b, off_c)), f"offset identity {m}")
        p = [[min(a*a, x*x, y*y) for a,x,y in zip(ur, br, cr)]
             for ur,br,cr in zip(ux, bx, cx)]
        z = [sum(p[(x+a) % n][(y+a) % n]*p[x][y]
                 for x in range(n) for y in range(n)) for a in range(n)]
        mass = sum(sum(row) for row in p)
        require(mass**2/n <= sum(z) <= direct, f"common min intensity {m}")
    print("two distinct rational cavities: 5 Schur identities; 8 exact offset and common-intensity controls")
    # Use an orthogonal rational (not necessarily normalized) eigenbasis of the
    # Householder U; the corresponding eigenprojections are exactly rational.
    basis = [[Fraction(x) for x in v]]
    for j in range(n):
        q = [Fraction(i == j) for i in range(n)]
        for col in basis:
            factor = sum(x*y for x,y in zip(q, col)) / sum(x*x for x in col)
            q = [x-factor*y for x,y in zip(q, col)]
        if any(q):
            basis.append(q)
    require(len(basis) == n, "eigenbasis size")
    weight = [[x*x/sum(y*y for y in col) for x in col] for col in basis]
    pi = [[sum(col[i//n]*col[i%n]*col[j//n]*col[j%n]
                   / sum(x*x for x in col)**2 for col in basis)
           for j in range(n*n)] for i in range(n*n)]
    wx = kron(u, u)
    require(matmul(wx, pi) == pi and matmul(pi, pi) == pi, "rank-N stationary projection")
    powers, up = [eye(n*n), wx], [eye(n), u]
    for _ in range(2, 6):
        powers.append(matmul(powers[-1], wx))
        up.append(matmul(up[-1], u))
    for m in range(1, 3):
        for k in range(1, 4):
            am, an = minus(powers[m], pi), minus(powers[k], pi)
            totals = []
            for x in range(n):
                xx = [x*n+i for i in range(n)]
                for y in range(n):
                    yy = [i*n+y for i in range(n)]
                    O = x*n+y
                    bare = sum(powers[m][a][b]*powers[k][b][a]
                               for a in xx if a != O for b in yy if b != O)
                    totals.append(bare)
                    expected = up[m+k][x][x]*up[m+k][y][y] - sum(col[x]*col[y] for col in weight)
                    got = sum(am[a][b]*an[b][a] for a in xx for b in yy)
                    require(got == expected, f"stationary quadratic {m,k,x,y}")
            trace = sum(up[m+k][x][x] for x in range(n))
            intersection = sum(up[m][x][x]*up[k][x][x] for x in range(n))
            require(sum(totals) == (trace-intersection)**2, f"bare intersection {m,k}")
    print("two strips: 150 stationary-stripped quadratic identities; 6 intersection identities")
    print("Finite algebra only; no native spectrum or asymptotic verification.")


if __name__ == "__main__":
    main()
