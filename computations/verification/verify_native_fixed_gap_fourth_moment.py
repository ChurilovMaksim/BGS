"""BGS-TRACE-2009 finite controls (scoped, not a proof of an asymptotic).

Exact: fixed-gap content/discriminant identities and unit-slope valuation
layers at small prime powers; the nonunit depth-projector adverse example.
Floating: direct cycle Fourier matrix elements of the native split dilation
at N=41,1681, including Parseval and independently direct-formed entries.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import math

import numpy as np


def ord_cap(x, p, bound):
    v = 0
    while v < bound and x % p == 0:
        v += 1
        x //= p
    return v


def exact_layers():
    """Check all frequency positions and prescribed degeneracy levels."""
    cases = 0
    layers = 0
    for p, n, t in ((5, 6, 4), (7, 4, 3), (41, 3, 5)):
        for r in range(n):
            m = n - r
            pr = p**r
            for a, b, kap in ((1, 1, 1), (2, -1, 3)):
                # Choose middle coefficient congruent to 0 or p^j;
                # no random sampling of the caustic.
                for want in [0] + [p**j for j in range(r + 1)]:
                    d = (a*b - want) * pow(kap, -1, p**n) % p**n
                    mid = a*b - kap*d
                    h = min(r, ord_cap(mid, p, n + 1))
                    small_mod_count = 0
                    deltas = []
                    for v in range(t * p**(m-1)):
                        l = pr*v + d
                        c = kap*v
                        ctilde = -kap*l
                        assert a*b + c*pr + ctilde == mid
                        e = min(h, ord_cap(v, p, n + 1))
                        content = min(ord_cap(b*pr, p, n + 1),
                                      ord_cap(mid, p, n + 1),
                                      ord_cap(a*c, p, n + 1))
                        assert content == e
                        if e >= m-1:
                            small_mod_count += 1
                            assert 2*r >= n-1
                        elif e < h:
                            assert (b*pr//p**e) % p == 0
                            assert (mid//p**e) % p == 0
                            assert (a*c//p**e) % p != 0
                        elif e < r:
                            assert (b*pr//p**e) % p == 0
                            assert (mid//p**e) % p != 0
                        else:
                            assert e == r and v % pr == 0 and mid % pr == 0
                            disc = (mid//pr)**2 - 4*b*(a*c//pr)
                            assert disc == (mid//pr)**2 - 4*a*b*kap*(v//pr)
                            deltas.append(disc)
                        cases += 1
                    assert small_mod_count <= t
                    if deltas:
                        M = m-r
                        assert len(deltas) == t*p**(M-1)
                        assert all(y-x == -4*a*b*kap
                                   for x, y in zip(deltas, deltas[1:]))
                        max_s = min(M-1, (2*M + 2)//3)
                        for s in range(max_s + 1):
                            count = sum(x % p**s == 0 for x in deltas)
                            assert count*p**s == len(deltas)
                            layers += 1
                        total = sum(p**ord_cap(x, p, max_s) for x in deltas)
                        # Exact truncated layer mean 1+(1-1/p)*max_s.
                        assert total*p == len(deltas)*(p+(p-1)*max_s)
    return cases, layers


def native_cycles(n):
    p = 41
    N = p**n
    T = 5*p**(n-1)
    rt = 17
    mod = p
    while mod < N:
        choices = [rt+i*mod for i in range(p) if (rt+i*mod)**2 % (p*mod) == 2]
        assert len(choices) == 1
        rt = choices[0]
        mod *= p
    lam = (3+2*rt) % N
    seen = set()
    by_depth = [[] for _ in range(n + 1)]
    for x in range(N):
        if x in seen:
            continue
        r = ord_cap(x, p, n)
        orbit = []
        y = x
        while y not in seen:
            orbit.append(y)
            seen.add(y)
            y = lam*y % N
        assert y == x
        assert len(orbit) == (T//p**r if r < n else 1)
        by_depth[r].append(orbit)
    assert len(seen) == N
    assert [len(v) for v in by_depth] == [8]*n + [1]
    return by_depth


def cycle_fourth(n, a, b):
    p = 41
    N = p**n
    T = 5*p**(n-1)
    roots = native_cycles(n)
    at = {x:(ic, j) for ic, cyc in enumerate(roots[0]) for j, x in enumerate(cyc)}
    peaks = []
    for r, source in enumerate(roots):
        Tr = len(source[0])
        step = T//Tr
        mass = np.zeros((T, Tr), dtype=float)
        expected_total = 0
        for sc in source:
            for ic, tc in enumerate(roots[0]):
                field = np.zeros((T, Tr), dtype=complex)
                selected = []
                for h, x in enumerate(sc):
                    match = at.get((x+a) % N)
                    if match is None or match[0] != ic:
                        continue
                    target_h = match[1]
                    z = np.exp(2j*np.pi*((b*x) % N)/N)
                    field[target_h,h] += z
                    selected.append((target_h, h, z))
                expected_total += len(selected)
                ff = np.fft.ifft(np.fft.fft(field, axis=0), axis=1)*Tr/math.sqrt(T*Tr)
                # Independent direct finite character projection, including wraparound
                # of the ordinary target label. The Weyl midpoint is a constant
                # phase for this test and drops out of |.|^2.
                for d, v in ((0,0), (1,Tr-1), (-2,Tr//2)):
                    l = (step*v+d) % T
                    direct = sum(z*np.exp(2j*np.pi*(-l*h1/T + v*h2/Tr))
                                 for h1,h2,z in selected)/math.sqrt(T*Tr)
                    assert abs(direct - ff[l,v]) < 3e-10
                mass += abs(ff)**2
        assert abs(float(mass.sum())-expected_total) < 1e-8
        vv = np.arange(Tr)
        peak = max(float(np.sum(mass[(step*vv+d)%T, vv]**2))*N/(n+1)
                   for d in range(T))
        assert np.isfinite(peak) and peak > 0
        peaks.append(peak)
    # Exact adverse control: the phase gap sigma is off the bare tooth lattice.
    # All p-divisible positions shift by sigma; at their source tooth the
    # eight depth-zero labels stay fixed. Count ordered off-tooth pairs.
    if n >= 2:
        deep = [0]*T
        for r in range(1, n+1):
            Tr = len(roots[r][0])
            for v in range(Tr):
                deep[v*(T//Tr)] += len(roots[r])
        count = 8*sum(deep)
        assert count == 8*(N//p)
        assert count >= 64*(T//p) > 0
    return peaks


if __name__ == "__main__":
    cases, layers = exact_layers()
    print(f"PASS exact content branches {cases}; affine residue layers {layers}")
    for n in (1, 2):
        peak = cycle_fourth(n, 1, 1)
        print(f"PASS numerical projection/Parseval p=41 n={n}: max_d "
              "N*sum(m^2)/(n+1) by depth "+", ".join(f"{z:.8f}" for z in peak))
    print("PASS exact depth-projector counterexample pair density >= 320/1681")
    print("Scope: finite controls only; no large-N or fixed-strength claim.")
