"""Finite exact replay only; no physical asymptotic or Haar integration."""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
from random import Random


def poly_from_roots(roots, p):
    poly = [1]
    for root in roots:
        new = [0] * (len(poly) + 1)
        for j, c in enumerate(poly):
            new[j] = (new[j] - root * c) % p
            new[j + 1] = (new[j + 1] + c) % p
        poly = new
    return poly


def remainders(poly, p, bound):
    n = len(poly) - 1
    R = {0: [1] + [0] * (n - 1)}
    inv = pow(poly[0], -1, p)
    for i in range(1, bound + 1):
        a = R[i - 1]
        R[i] = [(x - a[-1] * c) % p for x, c in zip([0] + a[:-1], poly[:-1])]
        a = R[1 - i]
        R[-i] = [(x - a[0] * inv * c) % p
                 for x, c in zip(a[1:] + [0], poly[1:])]
    return R


def from_half(roots, poly, p):
    n = len(roots)
    k = (n - 1) // 2

    def leading(inverse):
        ps = [sum(pow(x, -j if inverse else j, p) for x in roots) % p
              for j in range(k + 1)]
        d = [1]
        for j in range(1, k + 1):
            d.append(-pow(j, -1, p) * sum(ps[r] * d[j-r]
                                            for r in range(1, j + 1)) % p)
        return d

    high = leading(False)
    low = [poly[0] * d % p for d in leading(True)]
    return low + list(reversed(high))


def run():
    rng = Random(230270)
    p = 101
    checks = half = 0
    cases = list(product(range(1, 5), repeat=3)) + [
        tuple(rng.randrange(1, 12) for _ in range(n))
        for n in range(2, 14) for _ in range(16)]
    for roots in cases:
        n = len(roots)
        P = poly_from_roots(roots, p)
        if n % 2:
            assert from_half(roots, P, p) == P
            half += 1
        R = remainders(P, p, 5*n)
        for which in range(n + 1):
            F = {m: (int(m == n + 1 + which) if which < n-1
                     else rng.randrange(-8, 9)) for m in range(n + 1, 2*n)}
            lhs = sum(f * (sum(pow(z, m, p) for z in roots)
                           * sum(pow(z, -m, p) for z in roots) - n)
                      for m, f in F.items())
            rhs = 0
            for M in range(n+1, 3*n):
                for d in range(1, n):
                    delta = F.get(M, 0) - F.get(M-d, 0)
                    if delta:
                        for a in range(n-d):
                            b = a+d
                            u, v = R[a+M], R[b-M]
                            rhs += delta * (u[a]*v[b] - u[b]*v[a])
            assert (lhs-rhs) % p == 0, (roots, F)
            checks += 1
    print(f"PASS: {checks} exact signed-mask identities; {half} half-trace reconstructions")


if __name__ == "__main__":
    run()
