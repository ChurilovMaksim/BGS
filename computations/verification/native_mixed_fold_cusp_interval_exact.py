"""Exact rational cusp geometry and separated image certificate. No spectral numerical approximation."""
import math, collections, sys, time
from fractions import Fraction as R
from functools import lru_cache
I = lambda x: (R(x), R(x))
dn = up = lambda x: x
A = lambda a, b: (dn(a[0] + b[0]), up(a[1] + b[1]))
neg = lambda a: (-a[1], -a[0])
S = lambda a, b: A(a, neg(b))

def M(a, b):
    v = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (dn(min(v)), up(max(v)))

def Q(a):
    if a[0] >= 0:
        return (dn(a[0] * a[0]), up(a[1] * a[1]))
    if a[1] <= 0:
        return (dn(a[1] * a[1]), up(a[0] * a[0]))
    return (R(0), up(max(a[0] * a[0], a[1] * a[1])))

def D(a, b):
    return M(a, (dn(1 / b[1]), up(1 / b[0])))

def sc(a, x):
    return M(a, I(x))

def ab(a):
    return max(abs(a[0]), abs(a[1]))

def infab(a):
    return R(0) if a[0] <= 0 <= a[1] else min(abs(a[0]), abs(a[1]))
vcoef = {4: (0, 1), 3: (0, -1)}
Vcoef = {1: (10, 1), 2: (0, R(1, 2)), 5: (0, R(1, 4)), 6: (-5, R(1, 2)), 7: (90, 0), 8: (-5, -R(1, 2)), 9: (0, -R(1, 4))}

def ds(cs, sin, cos, k):
    y = I(0)
    for n, (a, b) in cs.items():
        u = (a, b)
        for _ in range(k):
            u = (u[1], -u[0])
        if u[0]:
            y = A(y, sc(cos[n], u[0] * n ** k))
        if u[1]:
            y = A(y, sc(sin[n], u[1] * n ** k))
    return y

def dmax(cs, k):
    return sum(((abs(a) + abs(b)) * n ** k for n, (a, b) in cs.items()))

@lru_cache(maxsize=200000)
def td(j, l, h):
    t = (l + h) / 2
    r = up(h - l)
    tt = I(t)
    sq = Q(tt)
    den = A(I(1), sq)
    co = D(S(I(1), sq), den)
    si = D(sc(tt, 2), den)
    if j:
        co, si = (neg(co), neg(si))
    s = [I(0), si]
    c = [I(1), co]
    for n in range(2, 10):
        s.append(A(M(s[-1], co), M(c[-1], si)))
        c.append(S(M(c[-1], co), M(s[-2], si)))

    def dif(cs, k):
        value = ds(cs, s, c, k)
        dval = ab(ds(cs, s, c, k + 1))
        rad = up(up(dval * r) + up(up(r * r) * dmax(cs, k + 2) / 2))
        return A(value, (-rad, rad))
    return ([dif(vcoef, k) for k in range(5)], [dif(Vcoef, k) for k in (2, 3, 4)])

def cp(j, x0, x1, y0, y1):
    v, v1, v2, v3, v4 = td(j, x0, x1)[0]
    w2, w3, w4 = td(j, x0, x1)[1]
    c = (y0, y1)
    c2 = Q(c)
    m = S(I(1), c2)
    v12 = Q(v1)
    b0 = sc(v12, -4)
    b1 = neg(w2)
    b2 = sc(S(v12, M(v, v2)), 2)
    J = A(b0, A(M(b1, c), M(b2, c2)))
    if infab(J) > eps:
        return 1
    b0p = sc(M(v1, v2), -8)
    b1p = neg(w3)
    b2p = sc(S(M(v1, v2), M(v, v3)), 2)
    Jx = A(b0p, A(M(b1p, c), M(b2p, c2)))
    Jy = A(b1, sc(M(b2, c), 2))
    kx = neg(M(v, c))
    ky = sc(M(v1, m), -2)
    K = A(M(kx, Jx), M(ky, Jy))
    if infab(K) > eps:
        return 2
    H = A(w2, sc(M(A(v12, M(v, v2)), c), 2))
    L = S(sc(M(M(v, v1), Jx), 2), M(H, Jy))
    if m[0] > eps and infab(L) > eps:
        return 3
    if infab(Jx) <= eps and (m[0] <= eps or infab(Jy) <= eps):
        return 0
    b0pp = sc(A(Q(v2), M(v1, v3)), -8)
    b1pp = neg(w4)
    b2pp = sc(S(Q(v2), M(v, v4)), 2)
    Jxx = A(b0pp, A(M(b1pp, c), M(b2pp, c2)))
    Jxy = A(b1p, sc(M(b2p, c), 2))
    Jyy = sc(b2, 2)
    kkx = neg(A(M(kx, M(v1, c)), M(ky, v)))
    kky = A(sc(M(kx, M(v2, m)), -2), sc(M(ky, M(v1, c)), 4))
    KK = A(A(M(Q(kx), Jxx), sc(M(M(kx, ky), Jxy), 2)), A(M(Q(ky), Jyy), A(M(kkx, Jx), M(kky, Jy))))
    if infab(KK) > eps:
        return 4
    return 0
eps = R(1, 10 ** 8)
start = time.time()
for j in range(2):
    st = [(R(-1), R(1), R(-1), R(1), 0)]
    cnt = collections.Counter()
    deep = 0
    lft = 0
    while st:
        x0, x1, y0, y1, d = st.pop()
        tag = cp(j, x0, x1, y0, y1)
        if tag:
            cnt[tag] += 1
            deep = max(deep, d)
            continue
        if d >= 68:
            print('FAIL', j, x0, x1, y0, y1, d, td(j, x0, x1), flush=True)
            sys.exit(1)
        if (x1 - x0) * 8 >= y1 - y0:
            m = (x0 + x1) / 2
            st.extend(((x0, m, y0, y1, d + 1), (m, x1, y0, y1, d + 1)))
        else:
            m = (y0 + y1) / 2
            st.extend(((x0, x1, y0, m, d + 1), (x0, x1, m, y1, d + 1)))
        lft += 1
        if lft % 100000 == 0:
            print(j, lft, cnt, deep, len(st), time.time() - start, flush=True)
    print('PASS', j, cnt, 'deep', deep, 'time', time.time() - start, 'cache', td.cache_info(), flush=True)
eps = R(1, 10 ** 18)

def ff(j, x0, x1, y0, y1):
    v, v1, v2, v3, v4 = td(j, x0, x1)[0]
    w2, w3, w4 = td(j, x0, x1)[1]
    c = (y0, y1)
    c2 = Q(c)
    m = S(I(1), c2)
    v12 = Q(v1)
    b0 = sc(v12, -4)
    b1 = neg(w2)
    b2 = sc(S(v12, M(v, v2)), 2)
    J = A(b0, A(M(b1, c), M(b2, c2)))
    b0p = sc(M(v1, v2), -8)
    b1p = neg(w3)
    b2p = sc(S(M(v1, v2), M(v, v3)), 2)
    Jx = A(b0p, A(M(b1p, c), M(b2p, c2)))
    Jy = A(b1, sc(M(b2, c), 2))
    kx = neg(M(v, c))
    ky = sc(M(v1, m), -2)
    K = A(M(kx, Jx), M(ky, Jy))
    H = A(w2, sc(M(A(v12, M(v, v2)), c), 2))
    L = S(sc(M(M(v, v1), Jx), 2), M(H, Jy))
    b0pp = sc(A(Q(v2), M(v1, v3)), -8)
    b1pp = neg(w4)
    b2pp = sc(S(Q(v2), M(v, v4)), 2)
    Jxx = A(b0pp, A(M(b1pp, c), M(b2pp, c2)))
    Jxy = A(b1p, sc(M(b2p, c), 2))
    Jyy = sc(b2, 2)
    Kx = A(A(M(neg(M(v1, c)), Jx), M(kx, Jxx)), A(M(sc(M(v2, m), -2), Jy), M(ky, Jxy)))
    Ky = A(A(M(neg(v), Jx), M(kx, Jxy)), A(M(sc(M(v1, c), 4), Jy), M(ky, Jyy)))
    dtd = D(I(2), A(I(1), Q((x0, x1))))
    return (J, K, L, m, ((M(dtd, Jx), Jy), (M(dtd, Kx), Ky)))

def overlap(a, b, slack):
    x0, x1, y0, y1 = a
    z0, z1, w0, w1 = b
    return x0 <= z1 + slack and z0 <= x1 + slack and (y0 <= w1 + slack) and (w0 <= y1 + slack)
allgroups = []
for j in range(2):
    st = [(R(-1), R(1), R(-1), R(1))]
    leaves = []
    count = 0
    while st:
        x0, x1, y0, y1 = st.pop()
        J, K, L, m, _ = ff(j, x0, x1, y0, y1)
        count += 1
        if infab(J) > eps or infab(K) > eps or (m[0] > eps and infab(L) > eps):
            continue
        if x1 - x0 <= R(1, 2 ** 24) and y1 - y0 <= R(1, 2 ** 24):
            leaves.append((x0, x1, y0, y1))
            continue
        if (x1 - x0) * 8 >= y1 - y0:
            mid = (x0 + x1) / 2
            st.extend(((x0, mid, y0, y1), (mid, x1, y0, y1)))
        else:
            mid = (y0 + y1) / 2
            st.extend(((x0, x1, y0, mid), (x0, x1, mid, y1)))
    print('possible', j, len(leaves), 'evaluated', count, flush=True)
    groups = []
    for box in leaves:
        ix = [k for k, g in enumerate(groups) if overlap(box, g, R(1, 2 ** 17))]
        if not ix:
            groups.append(box)
            continue
        z = [box] + [groups[k] for k in ix]
        groups = [g for k, g in enumerate(groups) if k not in ix] + [(min((b[0] for b in z)), max((b[1] for b in z)), min((b[2] for b in z)), max((b[3] for b in z)))]
    print('groups', j, len(groups), flush=True)
    for g in sorted(groups):
        print(tuple(map(float, g)), tuple((str(x) for x in g)), flush=True)
        allgroups.append((j, g))

def fpad(x):
    return A(x, (-eps, eps))

def dfrac(x):
    return x[0] if x[0] == x[1] else (_ for _ in ()).throw(Exception(x))

def sqrtbox(a):
    if not a[0] >= 0:
        raise AssertionError('exact interval check at source line 139')
    sca = 2 ** 70

    def bot(x):
        return R(math.isqrt(x.numerator * sca ** 2 // x.denominator), sca)
    return (bot(a[0]), bot(a[1]) + R(1, sca))

def vd1(j, l, h):
    t = (l + h) / 2
    r = h - l
    tt = I(t)
    sq = Q(tt)
    den = A(I(1), sq)
    co = D(S(I(1), sq), den)
    si = D(sc(tt, 2), den)
    if j:
        co, si = (neg(co), neg(si))
    s = [I(0), si]
    c = [I(1), co]
    for n in range(2, 10):
        s.append(A(M(s[-1], co), M(c[-1], si)))
        c.append(S(M(c[-1], co), M(s[-2], si)))
    val = ds(Vcoef, s, c, 1)
    rad = ab(ds(Vcoef, s, c, 2)) * r + r * r * dmax(Vcoef, 3) / 2
    return A(val, (-rad, rad))

def gap(a, b):
    return max(R(0), a[0] - b[1], b[0] - a[1])
imgs = []
worst_contract = R(0)
worst_center = R(0)
for j, g in allgroups:
    x0, x1, y0, y1 = g
    xm = (x0 + x1) / 2
    ym = (y0 + y1) / 2
    xr = max(4 * (x1 - x0), R(1, 2 ** 23))
    yr = max(4 * (y1 - y0), R(1, 2 ** 21))
    X = (xm - xr, xm + xr)
    Y = (ym - yr, ym + yr)
    if not (infab(Y) > R(1, 100) and ab(Y) < R(1, 3)):
        raise AssertionError('exact interval check at source line 162')
    Ja, Ka, _, _, Bm = ff(j, xm, xm, ym, ym)
    U = tuple((tuple((dfrac(w) for w in row)) for row in Bm))
    aa, bb = U[0]
    cc, dd = U[1]
    det = aa * dd - bb * cc
    V = ((dd / det, -bb / det), (-cc / det, aa / det))
    _, _, _, _, Br = ff(j, *X, *Y)
    radius = (xr, yr)
    rat = R(0)
    cen = R(0)
    for i in range(2):
        rr = R(0)
        for l in range(2):
            entry = A(sc(fpad(Br[0][l]), V[i][0]), sc(fpad(Br[1][l]), V[i][1]))
            rr += ab(S(I(int(i == l)), entry)) * radius[l] / radius[i]
        rat = max(rat, rr)
        cen = max(cen, ab(A(sc(fpad(Ja), V[i][0]), sc(fpad(Ka), V[i][1]))) / radius[i])
    if not (rat < R(1, 4) and cen < R(1, 2)):
        raise AssertionError('exact interval check at source line 177')
    worst_contract = max(worst_contract, rat)
    worst_center = max(worst_center, cen)
    v, v1 = td(j, *X)[0][:2]
    M1 = fpad(A(vd1(j, *X), sc(M(M(v, v1), Y), 2)))
    M2 = M(Q(v), sqrtbox(S(I(1), Q(Y))))
    P2 = fpad(M2)
    N2 = fpad(neg(M2))
    if not P2[0] > 0:
        raise AssertionError('exact interval check at source line 182')
    imgs.extend(((M1, P2), (M1, N2)))
    print('newton', j, tuple(map(float, X)), tuple(map(float, Y)), 'C', float(rat), 'r', float(cen), 'image', tuple(map(float, M1)), tuple(map(float, P2)), flush=True)
dsep = min((max(gap(x[0], y[0]), gap(x[1], y[1])) for i, x in enumerate(imgs) for y in imgs[:i]))
if not (len(imgs) == 28 and dsep > R(1, 20)):
    raise AssertionError('exact interval check at source line 186')
print('PASS IMAGES', len(imgs), 'sep', float(dsep), 'contraction', float(worst_contract), 'center', float(worst_center), flush=True)
