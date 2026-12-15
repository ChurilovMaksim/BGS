#!/usr/bin/env python3
"""Exact finite controls for native half-translation pressure separation."""
from fractions import Fraction as Q
from itertools import product


def need(test, *details):
    if not test:
        raise ArithmeticError(details)


def add(a, b):
    out = dict(a)
    for k, (x, y) in b.items():
        w, z = out.get(k, (0, 0))
        v = (w + x, z + y)
        if v != (0, 0):
            out[k] = v
        elif k in out:
            del out[k]
    return out


def scale(a, s):
    return {k: (s * x, s * y) for k, (x, y) in a.items()}


def multiply(a, b):
    out = {}
    for (k, l), (x, y) in a.items():
        for (u, v), (z, w) in b.items():
            out = add(out, {(k + u, l + v): (x * z - y * w, x * w + y * z)})
    return out


def cq(n):
    return {(n, 0): (Q(1, 2), 0), (-n, 0): (Q(1, 2), 0)}


def sq(n):
    return {(n, 0): (0, Q(-1, 2)), (-n, 0): (0, Q(1, 2))}


def parity(s):
    return 1 - 2 * (s % 2)


def g_coefficients():
    one = {(0, 0): (Q(1), 0)}
    r = multiply(add(one, scale(cq(7), -1)), add(one, cq(1)))
    rhalf = {(k, l): (parity(k) * x, parity(k) * y)
             for (k, l), (x, y) in r.items()}
    cp = {(0, 1): (Q(-3, 10), Q(-2, 5)), (0, -1): (Q(-3, 10), Q(2, 5))}
    return add(add(add(cq(7), scale(r, Q(1, 10))),
                   scale(multiply(r, sq(1)), Q(1, 100))),
               add(scale(multiply(rhalf, cp), Q(1, 100)), scale(one, Q(-1, 10))))


def guarded_hessian(g):
    known = [-156848, -156752, 194448, 199152]
    out = []
    for (q, p), wanted in zip(product((0, 1), repeat=2), known):
        phase = lambda k, l: parity(k * q + l * p)
        a = -4 * sum(k * k * x * phase(k, l) for (k, l), (x, _) in g.items())
        d = -4 * sum(l * l * x * phase(k, l) for (k, l), (x, _) in g.items())
        e = -4 * sum(k * l * x * phase(k, l) for (k, l), (x, _) in g.items())
        qgrad = -2 * sum(k * y * phase(k, l) for (k, l), (_, y) in g.items())
        pgrad = -2 * sum(l * y * phase(k, l) for (k, l), (_, y) in g.items())
        need(d == e == qgrad == pgrad == 0, q, p, a, d, e, qgrad, pgrad)
        need(1000 * a == wanted, q, p, a, wanted)
        out.append(int(1000 * a))
    need(len(set(out)) == 4, out)
    return out


def covariance_jet(g):
    z = {}
    for (k, l), (x, y) in g.items():
        f = 4000 * (2 * k * k - l * l)
        if f == 0 or (x == y == 0):
            continue
        need(Q(f * x).denominator == Q(f * y).denominator == 1, k, l, x, y)
        z[k, l] = (int(f * x), int(f * y))
    need(len(z) == 32 and all(abs(k) <= 9 and abs(l) <= 1 for k, l in z), z)
    # Expanding-projection ratio 19 + 10 sqrt(2) < lambda^2 = 17 + 12 sqrt(2).
    need(1 ** 2 < 2, "strict positive projection margin")
    expect = {
        (1, 0): (16, 248957777600, -224, Q(972491317, 4000000)),
        (0, 1): (18, 23527200, -224, Q(735211, 32000000)),
        (1, 1): (18, 248951192800, 0, Q(311188991, 1280000)),
    }
    out = []
    for (r, s), wanted in expect.items():
        zz = {(k, l): (2 * x, 2 * y) for (k, l), (x, y) in z.items()
              if (k * r + l * s) % 2}
        lag0 = sum(x * x + y * y for x, y in zz.values())
        lag1 = imag1 = 0
        for (k, l), (x, y) in zz.items():
            u, v = zz.get((3 * k + 2 * l, 4 * k + 3 * l), (0, 0))
            lag1 += x * u + y * v
            imag1 += y * u - x * v
        result = len(zz), lag0, lag1, Q(lag0 + 2 * lag1, 64 * 4000 ** 2)
        need(imag1 == 0 and result == wanted, r, s, result, wanted, imag1)
        out.append(((r, s), result))
    pin, radius = Q(1, 10 ** 80), Q(1, 10 ** 19)
    err = Q(12, 100) * (pin / radius) ** 3 / (1 - pin / radius)
    need(err < Q(2, 10 ** 184), err)
    need(err < Q(735211, 32000000) * 9 * pin ** 2 / 10 ** 20, err)
    return out


def matmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def matvec(a, v):
    return tuple(sum(a[i][j] * v[j] for j in range(2)) for i in range(2))


def action(v, z):
    return (v[0] * z[1] - v[1] * z[0] + v[0] * v[1]) / Q(2)


def integral(v):
    return all(Q(a).denominator == 1 for a in v)


def witness():
    l = ((3, -4), (-2, 3))
    ident = ((1, 0), (0, 1))
    powers = [ident]
    for _ in range(193):
        powers.append(matmul(l, powers[-1]))
    need(all((powers[4][i][j] - ident[i][j]) % 8 == 0
             for i, j in product(range(2), repeat=2)), powers[4])
    need(Q(21, 20) ** 2 < Q(9, 8) < Q(11, 10) ** 2, "half-integer separation")
    hands = primitive = 0
    for m in range(1, 194, 4):
        d = tuple(tuple(powers[m][i][j] - ident[i][j] for j in range(2))
                  for i in range(2))
        t = Q(1, 2), Q(0)
        n = 1, 0
        r = matvec(d, t)
        det = d[0][0] * d[1][1] - d[0][1] * d[1][0]
        x = Q(d[1][1], det), Q(-d[1][0], det)
        y = 2 * x[0] + t[0], 2 * x[1] + t[1]
        xx = x[0] + t[0], x[1] + t[1]
        yy = y[0] + t[0], y[1] + t[1]
        need(integral(r) and tuple(a % 4 for a in r) == (1, 3), m, r)
        need(action(r, t) % 1 == Q(3, 4), m, r)
        vx, vy, ux, uy = (matvec(d, a) for a in (x, y, xx, yy))
        need(vx == n, m, vx, n)
        relative = vy[0] - vx[0], vy[1] - vx[1]
        need(relative == (uy[0] - ux[0], uy[1] - ux[1]), m, relative)
        need(tuple(a % 2 for a in relative) == (0, 1), m, relative)
        da = action(vy, y) - action(vx, x)
        db = action(uy, yy) - action(ux, xx)
        need((db - da) % 1 == Q(1, 2), m, da, db)
        need((da + db - 6 * action(n, x)) % 1 == 0, m, da, db)
        for z in (x, y, xx, yy):
            for d0 in range(1, m):
                if m % d0 == 0:
                    w = matvec(powers[d0], z)
                    need(not integral((w[0] - z[0], w[1] - z[1])), m, d0, z)
            primitive += 1
        hands += 1
    need((hands, primitive) == (49, 196), hands, primitive)
    return hands, primitive


def main():
    g = g_coefficients()
    print("protected scaled Hessians:", guarded_hessian(g))
    for (r, s), (n, v0, v1, c) in covariance_jet(g):
        print(f"half-shift {(r, s)} / 2: {n} modes, lags {v0}, {v1}, coefficient {c}")
    hands, primitive = witness()
    print(f"PASS: {hands} exact witness clocks, {primitive} primitive roots, rational disk remainder")


if __name__ == "__main__":
    main()
