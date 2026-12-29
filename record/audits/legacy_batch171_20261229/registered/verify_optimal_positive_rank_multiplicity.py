#!/usr/bin/env python3
"""BGS-TRACE-2014. Exact cyclic packing/prices/Palm coefficients, dense
floating spectral endpoint inversions, and adverse controls. Finite only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import factorial
import json
import random

import numpy as np


def blocks(n, d):
    verts = [{(j+i) % n for i in range(d)} for j in range(n)]
    ans = []
    for k in range(n//d + 1):
        for js in combinations(range(n), k):
            if all(verts[i].isdisjoint(verts[j]) for i, j in combinations(js, 2)):
                ans.append(js)
    return ans


def prices(h, d):
    return [sum(q*h[(j+q-1) % len(h)] for q in range(1, d))
            for j in range(len(h))]


def optimum(h, d, packs):
    c = prices(h, d)
    kmax = len(h)//d
    return [min(sum(c[j] for j in js) for js in packs if len(js) == k)
            for k in range(kmax+1)]


def path_dp(weights, d):
    """Cardinality-constrained minimum, linear starts spaced by >=d."""
    dp = [{0: 0}]
    for i, w in enumerate(weights):
        cur = dict(dp[-1])
        for k, old in dp[max(0, i+1-d)].items():
            cur[k+1] = min(cur.get(k+1, old+w), old+w)
        dp.append(cur)
    return dp[-1]


def cycle_dp(c, d):
    """Condition on whether and which unique chosen block contains vertex 0."""
    n = len(c)
    ans = path_dp(c[1:n-d+1], d)
    for start in [0] + list(range(n-d+1, n)):
        allowed = [c[(start+s) % n] for s in range(d, n-d+1)]
        for k, w in path_dp(allowed, d).items():
            v = w+c[start]
            ans[k+1] = min(ans.get(k+1, v), v)
    return [ans[k] for k in range(n//d+1)]


def cyclic_packing_checks():
    arrays = dual = cuts = 0
    rng = random.Random(2014)
    for n in range(3, 13):
        for d in range(2, min(6, n)+1):
            packs = blocks(n, d)
            hs = list(product((1, 3), repeat=n)) if n <= 8 else []
            hs += [tuple(rng.randrange(1, 23) for _ in range(n)) for _ in range(5)]
            hs += [tuple([1]*n), tuple(1 << j for j in range(n))]
            for i, h in enumerate(hs):
                c = prices(h, d)
                m = optimum(h, d, packs)
                assert m == cycle_dp(c, d)
                assert all(m[k-1] < m[k] for k in range(1, len(m)))
                assert all(2*m[k] <= m[k-1]+m[k+1] for k in range(1, len(m)-1))
                assert all(n*v <= k*d*(d-1)//2*sum(h) for k, v in enumerate(m))
                if len(set(h)) == 1:
                    assert m == [k*d*(d-1)//2*h[0] for k in range(len(m))]
                arrays += 1
                if i < len(hs)-2:
                    continue
                tw = [(js, sum(c[j] for j in js)) for js in packs]
                ts = [Q(0)] + [Q(1, b-a) for a, b in zip(m, m[1:])]
                pressures = [max(sum(max(0, 1-t*c[j]) for j in js)
                                 for js in packs) for t in ts]
                for bud in set(map(Q, m)) | {Q(a+b, 2) for a, b in zip(m, m[1:])}:
                    cap = max(len(js) for js, w in tw if w <= bud)
                    result = min(t*bud+p for t, p in zip(ts, pressures))
                    assert result.numerator//result.denominator == cap
                    dual += 1
                    for x in set(c):
                        ok = [j for j in range(n) if c[j] <= x]
                        excluded = {j for j in ok for k in ok if j != k and
                                    ((j-k) % n < d or (k-j) % n < d)}
                        cost = sum(c[j] for j in ok)
                        assert x*cap <= bud + x*len(ok)-cost
                        if cost <= bud:
                            assert cap >= len(ok)-len(excluded)
                        cuts += 1
    # Reversing all rotations really can change the optimum:
    # N=d=3, total turns price unit is 1/6 and budget is 4/6.
    h = (1, 2, 3)
    assert min(prices(h, 3)) == 5 and min(prices(h[::-1], 3)) == 4
    return arrays, dual, cuts


def independent_lifts():
    """Enumerate *all* increasing integer rank-r lifts, not inverse-constructed
    endpoint packings, including ties across the wrap and the case N=d."""
    visits = cases = wraps = 0
    for h in [(1, 1, 1), (1, 2, 3), (2, 1, 2, 3), (1, 2, 1, 3, 1),
              (1, 1, 1, 1, 1, 1), (1, 2, 2, 1, 1, 2)]:
        n, period = len(h), sum(h)
        th = [0]
        for x in h:
            th.append(th[-1]+x)
        ext = th[:-1]+[x+period for x in th]
        for d in range(2, min(n, 5)+1):
            r = d-1
            targets = [None]*(n//d+1)
            def search(i, eta, cost):
                nonlocal visits, wraps
                if i == n:
                    counts = Counter(v % period for v in eta)
                    assert max(counts.values()) <= d
                    ties = sum(v == d for v in counts.values())
                    for k in range(ties+1):
                        targets[k] = min(targets[k] if targets[k] is not None
                                         else cost, cost)
                    visits += 1
                    wraps += int(eta[0]+period == eta[-1] and ties > 0)
                    return
                lo = max(ext[i], eta[-1]) if eta else ext[i]
                hi = min(ext[i+r], eta[0]+period) if eta else ext[i+r]
                for v in range(lo, hi+1):
                    search(i+1, eta+[v], cost+v-ext[i])
            search(0, [], 0)
            m = optimum(h, d, blocks(n, d))
            assert targets == m
            cases += 1
    assert wraps > 0
    return cases, visits, wraps


def endpoint_realizations():
    rng = np.random.default_rng(8142014)
    tested = layers = crosscut = necessity = 0
    for n in (4, 6, 9, 12):
        h = rng.uniform(.7, 1.4, n)
        h = h/h.sum()
        th = np.r_[0., np.cumsum(h[:-1])]
        u = np.exp(2j*np.pi*th)
        diag = np.diag(u)
        for d in range(2, min(n, 6)+1):
            r = d-1
            for js in blocks(n, d):
                if not js or (n >= 9 and len(js) == 1 and js[0] not in (0, n-1)):
                    continue
                targets = [(j+r) % n for j in js]
                H = np.zeros((n, n), dtype=complex)
                rot = np.eye(n, dtype=complex)
                want = u.copy()
                for off in range(r):
                    idx = [(j+off) % n for j in js]
                    old, new = u[idx], u[targets]
                    s = sum((th[k]-th[i]) % 1 for i, k in zip(idx, targets))
                    assert 0 < s < 1
                    alpha = np.exp(2j*np.pi*s)
                    w = []
                    for i, z in enumerate(old):
                        num = np.prod(z-new)
                        den = (1-alpha)*z*np.prod(z-np.delete(old, i))
                        w.append(num/den)
                    w = np.array(w)
                    assert max(abs(w.imag)) < 1.e-10 and min(w.real) > 0
                    assert abs(w.sum()-1) < 1.e-10
                    vec = np.zeros(n, complex); vec[idx] = np.sqrt(w.real)
                    P = np.outer(vec, vec.conj())
                    H += s*P
                    rot = (np.eye(n)+(alpha-1)*P)@rot
                    want[idx] = new
                    layers += 1
                assert abs(H.trace().real-sum(prices(h, d)[j] for j in js)) < 1.e-10
                assert np.max(abs(rot.conj().T@rot-np.eye(n))) < 1.e-10
                evals, S = np.linalg.eigh(H)
                assert min(evals) > -1.e-10 and sum(evals > 1.e-8) <= r
                assert np.max(abs((S*np.exp(2j*np.pi*evals))@S.conj().T-rot)) < 1.e-10
                got = np.linalg.eigvals(rot@diag)
                for z in u:
                    assert sum(abs(got-z) < 1.e-7) == sum(abs(want-z) < 1.e-7)
                assert sum(sum(abs(want-z) < 1.e-7) == d for z in u) == len(js)
                tested += 1
                crosscut += int(any(j+r >= n for j in js))
            # Generic, unrelated PSD rotations test the necessity (cyclic lifts,
            # displacement sum); they have no intended repeated endpoints.
            for trial in range(7):
                G = rng.normal(size=(n, r))+1j*rng.normal(size=(n, r))
                Qm, _ = np.linalg.qr(G)
                s = rng.uniform(.1, 1, r); s *= (.04+.12*trial)/s.sum()
                R = np.eye(n)+(Qm*(np.exp(2j*np.pi*s)-1))@Qm.conj().T
                ys = np.sort(np.angle(np.linalg.eigvals(R@diag))/(2*np.pi) % 1)
                yy, tt = np.r_[ys, ys+1], np.r_[th, th+1]
                witness = False
                for a in range(n):
                    for z in (-1, 0, 1):
                        cand = yy[a:a+n]+z
                        if (min(cand-th) >= -1.e-8
                            and min(tt[r:r+n]-cand) >= -1.e-8
                            and abs((cand-th).sum()-s.sum()) < 1.e-8):
                            witness = True
                assert witness
                necessity += 1
    assert crosscut
    return tested, layers, crosscut, necessity


def polyadd(a, b):
    out = dict(a)
    for k, x in b.items():
        out[k] = out.get(k, 0) + x
    return {k:x for k,x in out.items() if x}


def polymul(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            k = tuple(a+b for a, b in zip(i, j))
            out[k] = out.get(k, 0)+x*y
    return {k:x for k,x in out.items() if x}


def polyscale(a, v):
    return {k:x*v for k,x in a.items() if x*v}


def simplex(a):
    """Integral on s_i>0, sum s_i<=1 of a polynomial in the s_i."""
    v = Q(0)
    for aidx, x in a.items():
        v += x*Q(np_intprod(factorial(i) for i in aidx),
                 factorial(len(aidx)+sum(aidx)))
    return v


def np_intprod(seq):
    v = 1
    for x in seq:
        v *= x
    return v


def palm_coefficients(d):
    """First two Gram coefficients from a permutation expansion of sinc,
    independently of the continuous Fourier-Gram leading proof. Remove pi."""
    r, order = d-1, d*(d-1)//2+1
    zero = (0,)*r
    one = {zero: Q(1)}
    # s_i=i*(y_i-y_{i-1}); Jacobian is 1/r!.
    y = [{}]
    for q in range(1, d):
        e = tuple(int(i==q-1) for i in range(r))
        y.append(polyadd(y[-1], {e: Q(1, q)}))
    table = {}
    for i in range(d):
        for j in range(d):
            dif = polyadd(y[i], polyscale(y[j], -1))
            sq = polymul(dif,dif)
            terms, curr = [], one
            for k in range(order+1):
                terms.append(polyscale(curr, Q((-1)**k, factorial(2*k+1))))
                curr = polymul(curr, sq)
            table[i, j] = terms
    det = [{} for _ in range(order+1)]
    for p in permutations(range(d)):
        sgn = (-1)**sum(p[i]>p[j] for i,j in combinations(range(d),2))
        a = [one]+[{} for _ in range(order)]
        for j in range(d):
            b = [{} for _ in range(order+1)]
            for k in range(order+1):
                for h in range(order-k+1):
                    b[k+h] = polyadd(b[k+h], polymul(a[k], table[j,p[j]][h]))
            a = b
        for k in range(order+1):
            det[k] = polyadd(det[k], polyscale(a[k], sgn))
    assert all(not q for q in det[:order-1])
    aa, ee = (simplex(q)/factorial(r) for q in det[-2:])
    # Independent leading coefficient: rational moment determinant of [-1/2,1/2]
    # times integral of Vandermonde squared on the weighted-gap simplex.
    moment = lambda s: Q(0) if s%2 else Q(1, (s+1)*2**s)
    M = sum((-1)**sum(p[i]>p[j] for i,j in combinations(range(d),2))*
            np_intprod(moment(i+p[i]) for i in range(d)) for p in permutations(range(d)))
    V = one
    for i,j in combinations(range(d),2):
        df = polyadd(y[j],polyscale(y[i],-1))
        V = polymul(V,polymul(df,df))
    alt = Q(2**(d*(d-1)), np_intprod(factorial(i)**2 for i in range(d))) * M
    assert aa == alt*simplex(V)/factorial(r) and aa > 0 and ee < 0
    if d == 2:
        assert (aa, ee, ee/6) == (Q(1,9),Q(-2,225),Q(-1,675))
    return str(aa), str(ee)


def main():
    arrays, dual, cuts = cyclic_packing_checks()
    cases, lifts, wraps = independent_lifts()
    matrix, layers, crosscut, necessity = endpoint_realizations()
    coeff = {d:palm_coefficients(d) for d in (2,3)}
    print(json.dumps({"weighted_cycles":arrays, "dual_budgets":dual,
          "local_price_thresholds":cuts, "lift_arrays":cases, "integer_lifts":lifts,
          "cyclic_tie_lifts":wraps, "dense_endpoint_realizations":matrix,
          "orthogonal_layers":layers, "wrap_realizations":crosscut,
          "unrelated_positive_perturbations":necessity, "A_E_after_pi_removal":coeff,
          "scope":"finite controls only; no proof of the analytic process limit"},
          sort_keys=True))


if __name__ == "__main__":
    main()
