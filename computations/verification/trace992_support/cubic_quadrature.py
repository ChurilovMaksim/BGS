"""Exact integer interval replay of the finite truncated cubic-window samples."""
import json
from math import factorial

Q = 10**16
N_QUAD = 4096
SAMPLES = (1, 2, 3, 4, 6, 7, 8, 9)


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def fl(n, d):
    require(d > 0, "positive denominator")
    return n // d


def ce(n, d):
    return -fl(-n, d)


def nat(n):
    return (n * Q, n * Q)


def rat(n, d):
    return (fl(n * Q, d), ce(n * Q, d))


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def neg(a):
    return -a[1], -a[0]


def sub(a, b):
    return add(a, neg(b))


def mul(a, b):
    t = [x * y for x in a for y in b]
    return fl(min(t), Q), ce(max(t), Q)


def div(a, b):
    require(b[0] > 0, "strictly positive divisor interval")
    return (min(fl(x * Q, y) for x in a for y in b),
            max(ce(x * Q, y) for x in a for y in b))


def scale(a, k):
    return mul(a, nat(k))


def widen(a, e):
    require(e[1] >= 0, "nonnegative enclosure radius")
    return a[0] - e[1], a[1] + e[1]


def frac(a, p, q):
    return mul(a, rat(p, q))


def atan_inv(k):
    s = nat(0)
    for n in range(27):
        den = (2 * n + 1) * k ** (2 * n + 1)
        t = fl(Q, den), ce(Q, den)
        s = add(s, neg(t) if n % 2 else t)
    return widen(s, (0, ce(Q, 55 * k**55)))


def replay():
    pi = sub(scale(atan_inv(5), 16), scale(atan_inv(239), 4))

    def sin(x):
        k = fl(x[0] + pi[0], 2 * pi[0])
        a = sub(x, scale(pi, 2 * k))
        require(-32 * Q // 10 <= a[0] and a[1] <= 32 * Q // 10,
                "sine reduction")
        t = s = a
        y = neg(mul(a, a))
        for j in range(1, 16):
            t = frac(mul(t, y), 1, (2 * j) * (2 * j + 1))
            s = add(s, t)
        return widen(s, (0, 1))

    def eta(t):
        x = div(nat(1), t)
        if x[0] >= 20 * Q:
            return (0, 30000000)
        require(x[1] <= 21 * Q, "eta branch")
        y = frac(x, 1, 16)
        a = s = nat(1)
        for i in range(1, 25):
            a = frac(mul(a, y), 1, i)
            s = add(s, a)
        s = (s[0], s[1] + 1)
        for _ in range(4):
            s = mul(s, s)
        return div(nat(1), s)

    n = N_QUAD
    c = [nat(0) for _ in range(3)]
    rows = []
    require(32**33 * Q < 10**33 * factorial(33) and
            22**25 * Q < 16**25 * factorial(25) * 9 // 10,
            "Taylor guard")
    e20 = sum(fl(20**j, factorial(j)) for j in range(51))
    require(e20 > 333333334, "eta clip guard")
    etas = []
    for j in range(n):
        v = rat(2*j+1, 2*n)
        u = add(nat(1), v)
        a, b = eta(v), eta(sub(nat(1), v))
        etas.append((u, div(div(a, add(a, b)), mul(u, mul(u, u)))))
    for j in SAMPLES:
        a = frac(pi, 8*j, 41)
        aa, b = mul(a, a), scale(a, 2)
        require(a[1] <= 63 * Q // 10, "a bound")
        mid = integ = nat(0)
        for s, (u,p) in enumerate(etas):
            v = frac(b, 2*s+1, 2*n)
            mid = add(mid, mul(p, sin(mul(a,u))))
            integ = add(integ, div(sin(v),v))
        exact_amax = frac(pi,80,41)
        require(scale(exact_amax,3)[1] <= 186 * Q // 10, "variation cap")
        mid = widen(frac(mid,1,n),rat(42,10*n))
        integ = widen(frac(mul(integ,b),1,n),frac(mul(b,mul(b,b)),1,72*n*n))
        tail = add(frac(sin(b),1,8),
                   sub(frac(mul(a,sin(add(b,frac(pi,1,2)))),1,4),
                       frac(mul(aa,sub(frac(pi,1,2),integ)),1,2)))
        w = add(mid,tail)
        j5 = j % 5
        k = j5 if j5 <= 2 else 5-j5
        c[k] = add(c[k], w if j5 <= 2 else neg(w))
        rows.append([j, *map(str,w)])
    require(c[1][0] >= 258 * Q // 1000 and c[1][1] <= 269 * Q // 1000
            and c[2][0] >= 126 * Q // 1000 and c[2][1] <= 136 * Q // 1000,
            "residues")
    return {"Q":str(Q),"pi":list(map(str,pi)),"c1":list(map(str,c[1])),
            "c2":list(map(str,c[2])),"rows":rows}


if __name__ == "__main__":
    print(json.dumps(replay(), sort_keys=True, separators=(",",":")))
