"""Exact outward interval replay of the actual two-kick cusp and rank bounds.
All numerical checks remain active under Python -OO.
"""
from fractions import Fraction as F
from decimal import Decimal
D = 10 ** 24
ONE = (D, D)
ZERO = (0, 0)

def I(x):
    a = F(x) * D
    return (a.numerator // a.denominator, -(-a.numerator // a.denominator))

def add(*a):
    return (sum((x[0] for x in a)), sum((x[1] for x in a)))

def neg(a):
    return (-a[1], -a[0])

def sub(a, b):
    return add(a, neg(b))

def mul(a, b):
    v = [x * y for x in a for y in b]
    return (min(v) // D, -(-max(v) // D))

def scale(a, n):
    return (a[0] * n, a[1] * n) if n >= 0 else (a[1] * n, a[0] * n)

def div(a, n):
    if not n > 0:
        raise AssertionError('exact interval check at original line 15')
    return (a[0] // n, -(-a[1] // n))

def mid(a):
    x = sum(a) // 2
    return (x, x)

def hi(a):
    return max(map(abs, a))

def minabs(a):
    return min(map(abs, a)) if a[0] * a[1] > 0 else 0

def at(r):
    s = sum(((-1) ** j * F(1, (2 * j + 1) * r ** (2 * j + 1)) for j in range(50)))
    return (s, s + F(1, 101 * r ** 101))
l, h = at(5)
k, m = at(239)
PI = (I(16 * l - 4 * m)[0], I(16 * h - 4 * k)[1])
TWO_PI = scale(PI, 2)
if not D * 3 < TWO_PI[0] < TWO_PI[1] < 7 * D:
    raise AssertionError('exact interval check at original line 25')

def trig(x):
    cyc = (sum(x) + sum(PI)) // sum(TWO_PI)
    x = sub(x, scale(TWO_PI, cyc))
    if not hi(x) < 4 * D:
        raise AssertionError('exact interval check at original line 29')
    xx = neg(mul(x, x))
    a = b = ONE
    c = d = x
    for i in range(1, 26):
        a = div(mul(a, xx), (2 * i - 1) * (2 * i))
        c = div(mul(c, xx), 2 * i * (2 * i + 1))
        b = add(b, a)
        d = add(d, c)
    return ((b[0] - 1, b[1] + 1), (d[0] - 1, d[1] + 1))

def cos_sin_9(x):
    c, s = trig(x)
    ret = [(ONE, ZERO), (c, s)]
    for i in range(2, 10):
        a, b = ret[-1]
        ret.append((sub(mul(a, c), mul(b, s)), add(mul(a, s), mul(b, c))))
    return ret
ac = {0: 10, 1: -10, 6: -5, 7: 10, 8: -5}
vc = {1: 100, 6: -50, 7: 900, 8: -50}
vs = {1: 10, 2: 5, 5: F(5, 2), 6: 5, 8: -5, 9: F(-5, 2)}

def derivatives(x):
    tr = cos_sin_9(x)
    a = div(add(*(scale(tr[n][0], w) for n, w in ac.items())), 1000)
    a1 = div(add(*(scale(tr[n][1], -n * w) for n, w in ac.items())), 1000)
    a2 = div(add(*(scale(tr[n][0], -n * n * w) for n, w in ac.items())), 1000)
    v2 = div(add(*(scale(tr[n][0], int(-2 * n * n * w)) for n, w in vc.items()), *(scale(tr[n][1], int(-2 * n * n * w)) for n, w in vs.items())), 2000)
    return (a, a1, a2, v2)

def ph(x):
    c, s = trig(x)
    return (div(add(scale(c, -3), scale(s, 4)), 5), div(add(scale(s, -3), scale(c, -4)), 5))

def vals(u, v, m):
    a, a1, a2, v2 = derivatives(u)
    b, b1, b2, w2 = derivatives(v)
    p = div(add(v, scale(u, -3), scale(PI, 2 * m)), 4)
    q = div(add(scale(v, 3), neg(u), scale(PI, 6 * m)), 4)
    c, s = ph(p)
    e, t = ph(q)
    X = add(v2, mul(sub(a2, div(scale(a, 9), 16)), c), div(scale(mul(a1, s), 3), 2), neg(div(mul(b, e), 16)))
    Y = add(w2, mul(sub(b2, div(scale(b, 9), 16)), e), neg(div(scale(mul(b1, t), 3), 2)), neg(div(mul(a, c), 16)))
    C = add(neg(div(mul(a1, s), 4)), div(scale(mul(a, c), 3), 16), div(mul(b1, t), 4), div(scale(mul(b, e), 3), 16))
    return (X, Y, C)
centers = [div(scale(PI, 2 * i + 1), 14) for i in range(14)]
worst = 0
low = D
at_min = None
for m in range(4):
    for i, p in enumerate(centers):
        for j, q in enumerate(centers):
            u, v = (mid(p), mid(q))
            for _ in range(13):
                X, Y, C = vals(u, v, m)
                u = mid(sub(u, div(scale(X, 10 * (-1) ** i), 3087)))
                v = mid(sub(v, div(scale(Y, 10 * (-1) ** j), 3087)))
                if not max(hi(sub(u, p)), hi(sub(v, q))) < I('0.03')[0]:
                    raise AssertionError('exact interval check at original line 74')
            X, Y, C = vals(u, v, m)
            err = max(hi(X), hi(Y))
            worst = max(err, worst)
            if not err < I('1e-9')[0]:
                raise AssertionError('exact interval check at original line 77')
            if not minabs(C) > I('7.7e-7')[1]:
                raise AssertionError('exact interval check at original line 80')
            if minabs(C) < low:
                low = minabs(C)
                at_min = (m, i, j)
print('boxes', 4 * 14 * 14, 'worst residual', Decimal(worst) / D, 'C lower at centers', Decimal(low) / D, 'at', at_min)
from math import comb

def uders(x):
    tr = cos_sin_9(x)
    a = []
    b = []
    for k in range(4):
        a.append(div(add(*(scale(tr[n][k % 2], w * n ** k * (-1) ** (k // 2 + k % 2)) for n, w in ac.items())), 1000))
        b.append(div(add(*(scale(tr[n][k % 2], int(2 * w * n ** k) * (-1) ** (k // 2 + k % 2)) for n, w in vc.items()), *(scale(tr[n][1 - k % 2], int(2 * w * n ** k) * (-1) ** (k // 2)) for n, w in vs.items())), 2000))
    return (a, b)

def c_os(c, s, k):
    return [c, neg(s), neg(c), s][k % 4]
spec = ((2, 0), (0, 2), (1, 1), (3, 0), (2, 1), (1, 2), (0, 3), (1, 0), (0, 1))
coefU = {(k, l, i): (comb(k, i) * (-3) ** i, 4 ** (i + l)) for k, l in spec for i in range(k + 1)}
coefV = {(k, l, i): (comb(l, i) * 3 ** i * (-1) ** k, 4 ** (i + k)) for k, l in spec for i in range(l + 1)}

def cv(u, v, m):
    a, B = uders(u)
    b, E = uders(v)
    p = div(add(v, scale(u, -3), scale(PI, 2 * m)), 4)
    q = div(add(scale(v, 3), neg(u), scale(PI, 6 * m)), 4)
    c, s = ph(p)
    e, t = ph(q)

    def der(k, l):
        x = [B[k]] if l == 0 else []
        if k == 0:
            x.append(E[l])
        for i in range(k + 1):
            n, o = coefU[k, l, i]
            x.append(div(scale(mul(a[k - i], c_os(c, s, i + l)), n), o))
        for i in range(l + 1):
            n, o = coefV[k, l, i]
            x.append(div(scale(mul(b[l - i], c_os(e, t, i + k)), n), o))
        return add(*x)
    return [der(k, l) for k, l in spec]

def sign(x):
    return 1 if x[0] > 0 else -1 if x[1] < 0 else 0

def ratio(U, R, T, V):
    ss = -sign(U) * sign(V)
    if not ss != 0:
        raise AssertionError('exact interval check at original line 115')
    base = (I('.8')[0], I('1.3')[1])
    left, right = base if ss == 1 else neg(base)

    def poly(z):
        return add(mul(add(mul(add(mul(U, z), scale(R, 3)), z), scale(T, 3)), z), V)
    if not (sign(poly((left, left))) == -sign(U) and sign(poly((right, right))) == sign(U)):
        raise AssertionError('exact interval check at original line 119')
    for k in range(40):
        r = (left + right) // 2
        w = poly((r, r))
        sg = sign(w)
        if not sg:
            eps = hi(w) // 400 + 2
            return (r - eps, r + eps)
        if sg == sign(U):
            right = r
        else:
            left = r
    return (left, right)

def Div(a, b):
    if b[1] < 0:
        return Div(neg(a), neg(b))
    if not b[0] > 0:
        raise AssertionError('exact interval check at original line 131')
    vlo = min((x * D // y for x in a for y in b))
    vhi = max((-(-x * D // y) for x in a for y in b))
    return (vlo, vhi)
images = []
wr = 0
for m in range(4):
    for i, p in enumerate(centers):
        for j, q in enumerate(centers):
            u, v = (mid(p), mid(q))
            for _ in range(12):
                X, Y, C, U, R, T, V, B, E = cv(u, v, m)
                rr = ratio(U, R, T, V)
                u = mid(sub(u, div(scale(add(X, Div(C, rr)), 10 * (-1) ** i), 3087)))
                v = mid(sub(v, div(scale(add(Y, mul(C, rr)), 10 * (-1) ** j), 3087)))
                if not max(hi(sub(u, p)), hi(sub(v, q))) < I('0.035')[0]:
                    raise AssertionError('exact interval check at original line 145')
            X, Y, C, U, R, T, V, B, E = cv(u, v, m)
            rr = ratio(U, R, T, V)
            err = max(hi(add(X, Div(C, rr))), hi(add(Y, mul(C, rr))))
            if not err < I('1e-8')[0]:
                raise AssertionError('exact interval check at original line 148')
            wr = max(wr, err)
            e = I('1e-8')[1]
            images.append(((B[0] - e, B[1] + e), (E[0] - e, E[1] + e), (m, i, j)))
sgap = D
labels = None
for i, (b, e, p) in enumerate(images):
    for c, f, q in images[:i]:
        gap = max(b[0] - c[1], c[0] - b[1], e[0] - f[1], f[0] - e[1])
        if not gap > I('1e-4')[1]:
            raise AssertionError('exact interval check at original line 157')
        if gap < sgap:
            sgap = gap
            labels = (p, q)
print('cusps', len(images), 'worst residual', Decimal(wr) / D, 'image separation', Decimal(sgap) / D, 'at', labels)
