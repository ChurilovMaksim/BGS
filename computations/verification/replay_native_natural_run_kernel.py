#!/usr/bin/env python3
"""Directed integer replay of the unit-radius local four/five-cycle kernels.

Only Python's unbounded integers. See the finite-error proof in the companion
note; this is a transfer quadrature, not a diagonalization or a Monte Carlo.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from math import isqrt
from operator import mul

n = 192
P = 1 << 180
D = 1 << 90


def atan_inv(a):
    return sum(((-1) ** i * P) // ((2 * i + 1) * a ** (2 * i + 1)) for i in range(105))


pi = 16 * atan_inv(5) - 4 * atan_inv(239)
root = isqrt(2 * P ** 2)


def wave(t):
    """Approximate exp(i t/P), in units of P, for |t/P| <= 420."""
    assert abs(t) <= 420 * P
    t //= 512
    b = r = P
    s = 0
    for j in range(1, 61):
        b = b * t // (j * P)
        if (j // 2) & 1:
            if j & 1:
                s -= b
            else:
                r -= b
        elif j & 1:
            s += b
        else:
            r += b
    for _ in range(9):
        r, s = (r * r - s * s) // P, (2 * r * s) // P
    return r, s


def weights():
    cs = [wave(j * pi // (2 * n))[0] for j in range(4 * n)]
    T = [[cs[((2 * i + 1) * j) % (4 * n)] for j in range(n + 1)]
         for i in range(n)]
    x = [(P + row[1]) // 2 for row in T]
    A = []
    for i in range(n):
        t = x[i]
        J = [t, t * t // P - t]
        for j in range(2, n):
            plus = (T[i][j + 1] - (-1) ** (j + 1) * P) // (j + 1)
            minus = (T[i][j - 1] - (-1) ** (j - 1) * P) // (j - 1)
            J.append((plus - minus) // 4)
        A.append(row_weights(J, T))
    W = row_weights([P // (1 - j * j) if j % 2 == 0 else 0 for j in range(n)], T)
    return x + [P + t for t in x], A, W


def row_weights(J, T):
    return [(J[0] * P + 2 * sum(map(mul, J[1:], row[1:n]))) * D
            // (n * P * P) for row in T]




def phase(R):
    a, b = [], []
    for i, x in enumerate(X):
        u = [a[j][i] for j in range(i)]
        v = [b[j][i] for j in range(i)]
        for y in X[i:]:
            c, s = wave(R * x * y // (P * P))
            u.append(c * D // P)
            v.append(s * D // P)
        a.append(u)
        b.append(v)
    return a, b


def twist(u, v, C, S, direction):
    for i in range(len(u)):
        for j in range(len(u[0])):
            a, b = u[i][j], v[i][j]
            c, s = C[i][j], direction * S[i][j]
            u[i][j], v[i][j] = (a * c - b * s) // D, (a * s + b * c) // D


def box(rows, radius, parity):
    out = []
    for row in rows:
        f = row[:n]
        w0 = sum(map(mul, W, f))
        A0 = [sum(map(mul, a, f)) for a in A]
        if len(row) == 2 * n:
            g = row[n:]
            w1 = sum(map(mul, W, g))
            A1 = [sum(map(mul, a, g)) for a in A]
        else:
            w1, A1 = 0, [0] * n
        nxt = [(w0 + parity * A0[n - 1 - i] + A1[i]) // D for i in range(n)]
        if radius == 2:
            nxt.extend((w0 + w1 - value) // D for value in A0)
        out.append(nxt)
    return out


def transpose(rows):
    return [list(row) for row in zip(*rows)]


def integral(u):
    return (4 * sum(a * sum(map(mul, W, row)) for a, row in zip(W, u))) // (D * D)


def table(R):
    C, S = phase(R)
    u = [[D] * n for _ in range(n)]
    v = [[0] * n for _ in range(n)]
    ans = []
    for j in range(1, 5):
        twist(u, v, C, S, -1)
        ans.append(integral(u) * R ** j // (2 * pi) ** j)
        if j == 4:
            break
        radius = min(j + 1, 4 - j)
        u, v = box(u, radius, 1), box(v, radius, -1)
        twist(u, v, C, S, 1)
        u = transpose(box(transpose(u), radius, 1))
        v = transpose(box(transpose(v), radius, -1))
    return ans


def main():
    global X, A, W
    X, A, W = weights()
    a = 4 * pi * root // P
    hi = table(a * (3 * P + 2 * root) // P)
    lo = table(a)
    windows = [(2120, 2123), (-7815, -7813), (-10328, -10325), (-13068, -13065)]
    for j, (x, y, (l, r)) in enumerate(zip(lo, hi, windows), 2):
        # The companion proof bounds the total analytic, rounding and
        # physical-perturbation error by 1/10^6 for the difference.
        assert (10 * l + 1) * D < (y - x) * 10 ** 6 < (10 * r - 1) * D
        print("cycle", j, "floor(10^10 * replay)", (y - x) * 10 ** 10 // D,
              "certified interval", l, r, "over 10^5")


if __name__ == "__main__":
    main()
