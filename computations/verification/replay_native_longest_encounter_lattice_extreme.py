#!/usr/bin/env python3
"""Exact finite guards for X/XI: cyclic clumps, Pell tail, transfer split and window exponents.

No assertion about a renewal limit, a Gibbs law or a quantum eigenvalue is tested here.
Run with standard Python 3 (no third-party dependencies).
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from math import factorial
import json


def cyclic_counts():
    words = seam_runs = 0
    for m in range(1, 15):
        for bits in range(1 << m):
            words += 1
            g, starts = [0]*(m+4), [0]*(m+2)
            full = bits == (1 << m)-1
            longest = m if full else 0
            for i in range(m):
                k = 0
                while k < m+3 and bits >> ((i+k) % m) & 1:
                    k += 1
                    g[k] += 1
                if k and not (bits >> ((i-1) % m) & 1):
                    assert 0 < k < m
                    starts[k] += 1
                    seam_runs += int(i+k > m)
                    longest = max(longest, k)
            assert g[1] == sum((bits >> i) & 1 for i in range(m))
            tail = 0
            for j in range(m, 0, -1):
                tail += starts[j]
                assert starts[j] == g[j]-2*g[j+1]+g[j+2]
                assert tail == g[j]-g[j+1]
                assert (longest < j) == (tail == 0 and not full)
            if not full:
                assert sum(k*x for k, x in enumerate(starts)) == g[1]
                assert sum(k*k*x for k, x in enumerate(starts)) == g[1]+2*sum(g[2:])
    return words, seam_runs


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def mul(x, y):
    return x[0]*y[0]+2*x[1]*y[1], x[0]*y[1]+x[1]*y[0]


def pell_guard():
    # A pair (a,b) denotes a+b sqrt(2).  Q=3-2 sqrt(2), sqrt(Q)=sqrt(2)-1.
    one, minus, C, Q = (1, 0), (-1, 0), (0, 8), (3, -2)
    sub = lambda x, y: add(x, mul(minus, y))
    p = sub(one, Q)
    powers = {0: one}
    for i in range(1, 181):
        powers[i] = mul(powers[i-1], (-1, 1))
        powers[-i] = mul(powers[1-i], (1, 1))
        assert mul(powers[i], powers[-i]) == one
    q = lambda i: powers[2*i]
    assert q(1) == Q
    c = lambda k: mul(C, q(k-1))
    mark = lambda k: add(sub(c(k), mul((2, 0), c(k+1))), c(k+2))
    tail = (0, 0)
    for k in range(80, 0, -1):
        assert mark(k) == mul(c(k), mul(p, p))
        tail = add(tail, mark(k))
        assert add(tail, mul(p, c(81))) == sub(c(k), c(k+1))
    phases = 0
    for base in range(8, 41):
        for twice_r in (0, 1, 2):  # Both sides of the lattice seam are tested.
            normalized_intensity = powers[-2*base-twice_r]  # C(1-Q) Lambda
            for j in range(-6, 12):
                n = base+j
                assert mul(normalized_intensity, q(n)) == powers[2*j-twice_r]
                assert mul(mul(normalized_intensity, p), q(n-1)) == mul(p, powers[2*j-2-twice_r])
                phases += 1
    return 80, phases


def transfer_guard():
    # Backward kernels: terminal state i to preceding state j. Nonconstant h.
    P = ((F(2, 5), F(3, 5)), (F(3, 10), F(7, 10)))
    mu = (F(1, 3), F(2, 3))
    h = (F(2), F(3))
    R = ((F(3, 4), F(1, 4)), (F(1, 3), F(2, 3)))
    T = tuple(tuple(R[i][j]*h[i]/h[j] for j in range(2)) for i in range(2))
    assert tuple(sum(mu[i]*P[i][j] for i in range(2)) for j in range(2)) == mu
    apply = lambda v: tuple(sum(T[i][j]*v[j] for j in range(2)) for i in range(2))
    assert apply(h) == h
    A = (F(5, 3), F(7, 4))
    powers = [A]
    for _ in range(10):
        powers.append(apply(powers[-1]))
    def mark(path):
        return 1+sum(F(j, 2**k) for k, j in enumerate(reversed(path)))
    cases = 0
    for n in range(11):
        full = [F(0)]*(n+1)
        for word in product((0, 1), repeat=n+1):
            untwisted, correction = mu[word[-1]], F(1)
            for a, b in zip(word, word[1:]):
                untwisted *= P[b][a]
                correction *= T[b][a]/P[b][a]
            for r in range(n+1):
                full[r] += untwisted*correction*A[word[0]]*mark(word[n-r:])
        for r in range(n+1):
            split = F(0)
            for right in product((0, 1), repeat=r+1):
                v = mu[right[-1]]*powers[n-r][right[0]]*mark(right)
                for a, b in zip(right, right[1:]):
                    v *= T[b][a]
                split += v
            assert split == full[r]
            cases += 1
    return cases


def windows():
    # Rational exponential bounds by Taylor, including positive geometric tail.
    partial = lambda x: sum(x**j/factorial(j) for j in range(21))
    a, b = F('1.76'), F('1.764')
    assert partial(a)+a**21/factorial(21)/(1-a/22) < F('5.828')
    assert F('1.414')**2 < 2 < F('1.4145')**2
    assert partial(b) > F('5.829')
    assert F('.56')*b < F('.995')
    assert F('1.16')*a == F('2.0416')
    assert 2-F('.995')*F('1.999') < F('.012')
    assert F('.012')/a < F('.04') < F('.05')*F('.995')
    assert 2*F('1.999')-1-2-F('1.77')*F('.05') > F('.90')
    assert 2*a/b-1 > F('.99')
    return True


if __name__ == '__main__':
    words, seams = cyclic_counts()
    marks, levels = pell_guard()
    print(json.dumps(dict(cyclic_words=words, wrapped_starts=seams,
                          exact_pell_marks=marks, shifted_levels=levels,
                          transfer_splits=transfer_guard(),
                          window_margins=windows()), sort_keys=True))
