#!/usr/bin/env python3
"""Exact native 7-power partial returns: physical signed jets, not a band limit.

Periodic midpoint T(a,b)|x> = e_N(b(x-a/2)) |x-a>. The coupling is
exp(i N tau A). All bounds are integer or rational; the trace-norm lemma
and the passage from one marked date to arbitrary Taylor order are analytic
inputs, not inferred from a finite scan.
"""
import hashlib
import json
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path


CLOCKS = range(22, 28)
DEN = 4000
DOM = {(0, -7), (0, 7)}


def need(ok, what):
    if not ok:
        raise ArithmeticError(what)


def neg(w):
    return -w[0], -w[1]


def mul(z, w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]


def l1(z):
    return abs(z[0])+abs(z[1])


def norm(w):
    return w[0]**2-2*w[1]**2


def coeff(k, l):
    # 4000 c(k,l), ordinary midpoint; cf. replay_edge_sine_variance.py.
    def r(a):
        return {0: 4, 1: 2, 6: -1, 7: -2, 8: -1}.get(abs(a), 0)
    if l == 0:
        return (2000*(abs(k) == 7)+100*r(k)-400*(k == 0),
                5*(r(k+1)-r(k-1)))
    need(abs(l) == 1, 'physical Fourier support')
    t = (-1 if k % 2 else 1)*r(k)
    return -3*t, -4*l*t


def symbol():
    # Physical periodic midpoint coefficient d(x,y)=(-1)^(xy)c(y,x).
    g = {}
    for x in (-1, 0, 1):
        for y in range(-9, 10):
            z = coeff(y, x)
            if z != (0, 0):
                g[x, y] = neg(z) if x*y % 2 else z
    need(len(g) == 32 and (0, 0) not in g, 'nonzero centered symbol')
    need(all(g[neg(w)] == (z[0], -z[1]) for w, z in g.items()), 'reality')
    need(all(g[w] == (1800, 0) for w in DOM), 'dominant mass')
    for w in g:
        v = 7 if w in DOM else 1
        need(gcd(*w, 49) == v and (norm(w)//(v*v)) % 7, 'split units')
    vals = [norm(w) for w in g if w not in DOM]
    need(max(vals)-min(vals) < 343, 'no large primitive aliases')
    return g


def period(r, w):
    t = r-(w in DOM)
    return 3*7**(t-1) if t > 0 else 1


def direct_orbits(g, checks):
    # Unsplit S-orbits, not the diagonal chart. One date can hit each
    # target in at most one class modulo this period, including r=0.
    table = {}
    for r in range(6):
        Q = 7**r
        table[Q] = {}
        for w in g:
            x, y = start = w[0] % Q, w[1] % Q
            p = period(r, w)
            seen = {}
            for j in range(p):
                need((x, y) not in seen, 'premature marked return')
                seen[x, y] = j
                x, y = (3*x+4*y) % Q, (2*x+3*y) % Q
            need((x, y) == start and 3*Q <= 49*p, 'marked period or bound')
            checks['marked_orbits'] += 1
            checks['marked_dates'] += p
            for z in g:
                target = (-z[0] % Q, -z[1] % Q)
                if target in seen:
                    table[Q][z, w] = seen[target]
    return table


def split(w, D, N):
    x, y = w
    return (x+D*y) % N, ((D*y-x)*pow(2*D, -1, N)) % N


def pairs(g, Q, N, ab, u, table, old, checks):
    out = {}
    signed = Counter()
    m1 = m2 = 0
    for z in g:
        for w in g:
            a, b = ab[z]
            c, d = ab[w]
            if z in DOM or w in DOM:
                ok = z in DOM and w == neg(z)
            else:
                ok = ((norm(z)-norm(w)) % Q == 0 and
                      (-a*pow(c, -1, 7)) % 7 in (1, 2, 4))
            if Q in table:
                need(ok == ((z, w) in table[Q]), 'direct affine support')
                checks['direct_pair_tests'] += 1
            if not ok:
                continue
            p = (3*Q//49 if w in DOM else 3*Q//7)
            if Q in table:
                l = table[Q][z, w]
            else:
                base = old[z, w]
                hits = [j for j in range(base, p, p//7)
                        if (a+pow(u, j, Q)*c) % Q == 0]
                need(len(hits) == 1, 'unique lag lift')
                l = hits[0]
            need(0 <= l < p and (a+pow(u, l, Q)*c) % Q == 0 and
                 (b+pow(u, -l, Q)*d) % Q == 0, 'two-coordinate lag')
            out[z, w] = l
            if z not in DOM:
                v = mul(g[z], g[w])
                m1 += l1(g[z])*l1(g[w])
                m2 += l1(v)
                signed[(norm(z) % 7, (norm(z)-norm(w))//Q)] += v[0]
    want = (62, 154684, 126604) if Q == 49 else (46, 150988, 124444)
    need((len(out)-2, m1, m2) == want, 'primitive support/masses')
    ref = {(1, 0): 1600, (5, 0): 121200, (6, 0): 732}
    if Q == 49:
        ref.update({(1, -2): -800, (1, 2): -800, (6, -1): 0, (6, 1): 0})
    need(dict(signed) == ref, 'signed primitive masses with aliases')
    return out


def ket(a, b, c, d, v, X, N):
    # Direct ket action of T(a,b)T(c,d)D_v, rightmost factor first.
    half = (N+1)//2
    y = (v*X) % N
    return (y-c-a) % N, (d*(y-half*c)+b*(y-c-half*a)) % N


def histogram(g, ab, lags, N, D, u, s, checks):
    Q = N//7
    h = 3*N//343
    m = 7*h*s
    v = pow(u, m, N)
    need(gcd(1-v, N) == Q and (v-1)//Q % 7 == 2*s % 7, 'bare 1/7')
    need((pow(u, h, N)-1) % Q == 2*(Q//7), 'order lifting digit')
    hs = [Counter(), Counter()]
    gh = Counter()
    for (z, w), l in lags.items():
        a, b = ab[z]
        c0, d0 = ab[w]
        dom = z in DOM
        p = h if dom else 7*h
        count = m//p
        need(count == (7*s if dom else s), 'actual partial-clock multiplicity')
        q = a*b % 7
        delta = (norm(z)-norm(w))//Q
        t0 = None
        coeffs = mul(g[z], g[w])
        y = pow(u, l, N)
        step = pow(u, p, N)
        need(pow(step, 7, N)*c0 % N == c0, 'phase period')
        for j in range(7):
            c, d = y*c0 % N, pow(y, -1, N)*d0 % N
            y = y*step % N
            A, B = (a+c) % N, (b+d) % N
            need(A % Q == B % Q == 0, 'retained affine support')
            alpha, beta = A//Q, B//Q
            X = alpha*pow(2*s, -1, 7) % 7
            need(((1-v)*X+A) % N == 0, 'physical negative shift')
            cocycle = (a*d-b*c)*((N+1)//2) % N
            phase = (cocycle+B*(1+v)*X*((N+1)//2)) % N
            need(phase % Q == 0, 'seventh root')
            phase //= Q
            for x in ((range(N) if N == 343 else (X, X+7))):
                xout, e = ket(a, b, c, d, v, x, N)
                need((xout == x) == (x % 7 == X), 'ket fixed coset')
                if xout == x:
                    need(e == Q*phase, 'ket phase')
                checks['ket_actions'] += 1
            mult = (count+6-j)//7
            if dom:
                sign = z[1]//7
                need(l == 0 and cocycle == 0 and beta == sign*j % 7 and
                     X == -sign*D*j*pow(s, -1, 7) % 7, 'dominant coset')
                need(phase == -3*j*j*pow(s, -1, 7) % 7, 'dominant Gauss sign')
                gh[phase] += mult
                checks['dominant_lag_instances'] += mult
            else:
                t = b*alpha % 7
                if j == 0:
                    t0 = t
                need(t == (t0-2*q*j) % 7 and (a*beta+t-delta) % 7 == 0,
                     'primitive lag/alias')
                phi = 4*delta-t+t*(delta-t)*pow(2*s*q, -1, 7)
                need(phase == phi % 7, 'incomplete signed quadratic')
                for i, v0 in enumerate(coeffs):
                    hs[i][phase] += mult*v0
                checks['primitive_lag_instances'] += mult
            checks['phase_representatives'] += 1
    need(sum(gh.values()) == 14*s and gh[0] == 2*s and
         all(gh[t]+gh[-t % 7] == 4*s for t in range(1, 4)),
         'twice the real Gauss sum is a multiple of Phi_7')
    auto = [sum(gh[j]*gh[(j+t) % 7] for j in range(7)) for t in range(7)]
    need(auto == [4*s*s*v0 for v0 in (13, 6, 6, 6, 6, 6, 6)], 'Gauss norm')
    need(not any(hs[1].values()), 'conjugate labels remove imag coefficients')
    return hs[0]


def cosine_bounds():
    # x=2cos(2pi/7) is the unique root in (1,2); f is increasing there.
    lo, hi = F(1), F(2)
    for _ in range(64):
        x = (lo+hi)/2
        if x**3+x**2-2*x-1 < 0:
            lo = x
        else:
            hi = x
    need(lo**3+lo**2-2*lo-1 < 0 < hi**3+hi**2-2*hi-1, 'real embedding')
    # 2cos(2pi j/7) in the basis 1,x,x^2.
    t = [(F(2), F(2)), (lo, hi), (lo**2-2, hi**2-2),
         (1-hi-hi**2, 1-lo-lo**2)]
    return [t[min(i, 7-i)] for i in range(7)]


def energy(hist, s, cos):
    # E_s=(|H|^2)''(0)/(N m^2), not the Taylor coefficient E_s/2.
    lo = hi = F(0)
    for j in range(7):
        a, b = [-hist[j]*x/(3*s*DEN**2) for x in cos[j]]
        lo += min(a, b)
        hi += max(a, b)
    return lo, hi


def envelope(g, s, cos):
    # All n>=4: actual starting lag digits may vary. Enclose each
    # nonopposite pair independently, preserving the incomplete tail.
    lo = hi = F(0)
    count = 0
    for z in g.keys()-DOM:
        for w in g.keys()-DOM:
            a = (z[0]+3*z[1]) % 7
            c = (w[0]+3*w[1]) % 7
            if norm(z) != norm(w) or (-a*pow(c, -1, 7)) % 7 not in (1, 2, 4):
                continue
            q = norm(z) % 7
            r = mul(g[z], g[w])[0]
            options = []
            for t0 in ((0,) if w == neg(z) else range(7)):
                h = Counter()
                for j in range(s):
                    t = t0-2*q*j
                    h[(-t-t*t*pow(2*s*q, -1, 7)) % 7] += r
                options.append(energy(h, s, cos))
            lo += min(e[0] for e in options)
            hi += max(e[1] for e in options)
            count += 1
    need(count == 46, 'generic ordered pair envelope')
    return lo, hi


def weight(s):
    t = F(3*s, 49)
    return 16*max(0, 1-4*abs(t-F(3, 2)))**2


def certify(values):
    totals = [F(0), F(0)]
    boxes = [(-1644, -1625), (-1904, -1895), (566, 579), (1006, 1020),
             (-1880, -1864), (-1342, -1318)]
    for s, (e, f), (a, b) in zip(CLOCKS, values, boxes):
        need(F(a, 10**6) < e <= f < F(b, 10**6), 'canonical signs')
        t = F(3*s, 49)
        need(min(abs(e), abs(f))*t*t/2 > F(5, 10000), 'single-clock margin')
        totals[0] += e*weight(s)*t*t/2
        totals[1] += f*weight(s)*t*t/2
    need(F('-.013268') < totals[0] <= totals[1] < F('-.01263'), 'weighted jet')
    return totals


def outward(values, digits=12):
    a, b = values
    return [a*10**digits//1, -((-b*10**digits)//1)]


def constants():
    need(F(7*154684, 3*DEN**2) < F('.023'), 'absolute primitive bound')
    need(2*F(9, 20)**2*F(49, 3) == F(1323, 200), 'dominant normalization')
    need([s for s in range(1, 49) if s % 7 and weight(s)] == list(CLOCKS),
         'canonical partial clocks')
    mass = sum(map(weight, CLOCKS))
    need(mass == F(14496, 343), 'weight sum')
    need(F('1.84')**2*5*F(14, 3) < 9**2 and F('36.4')*5*F(14, 3) < 860,
         'chronological subblock constants')
    need(13*9*860 == 100620 and F(11, 4)*860**2 == 2033900, 'remainder constants')
    k2 = F(7**(3*56), 10**160)
    need(k2*57 < F(1, 10**16) < k2*343*58, 'literal range')
    rem = 100620*F(1, 10**8)+2033900*F(1, 10**16)
    need(rem < F('.001007'), 'amplitude remainder / kappa^2')
    need(F(1, 2)*F(7, 4)**2*(F(1323, 200)+F('.023'))+rem < 11,
         'amplitude difference / kappa^2')
    err = F(2, 7)*rem+121*F(1, 10**16)
    need(err < F('.000288') and mass*err < F('.0122'), 'energy errors / kappa^2')
    need(F('.01263')-mass*err > F('.00043'), 'strict partial deficit')
    # Stronger elementary endpoint check, not needed for the signs.
    x = F(735, 10**11)
    need(k2*57 < x*x, 'literal endpoint refinement')
    sharp = 100620*x+2033900*x*x
    need(mass*(F(2, 7)*sharp+121*k2) < F('.009'), 'sharper weighted remainder')


def main():
    checks = Counter()
    constants()
    g = symbol()
    table = direct_orbits(g, checks)
    cos = cosine_bounds()
    generic = [envelope(g, s, cos) for s in CLOCKS]
    broad = certify(generic)
    need(broad[1] < F('-.013152'), 'generic weighted upper bound')
    D = 3
    previous = {}
    totals = {}
    for n in range(2, 57):
        N, Q = 7**n, 7**(n-1)
        lifts = [x for x in range(D, N, Q) if x*x % N == 2]
        need(len(lifts) == 1 and lifts[0] % 7 == 3, 'Hensel lift')
        D = lifts[0]
        if n == 2:
            continue
        u = 3+2*D
        need(u*(3-2*D) % N == 1 and u % 7 == 2, 'split eigenvalues')
        ab = {w: split(w, D, N) for w in g}
        for z, (a, b) in ab.items():
            x, y = z
            need(split((3*x+4*y, 2*x+3*y), D, N) ==
                 (u*a % N, (3-2*D)*b % N), 'split intertwining')
            need(a % Q or b % Q, 'first derivative must vanish')
        previous = pairs(g, Q, N, ab, u, table, previous, checks)
        es = [energy(histogram(g, ab, previous, N, D, u, s, checks), s, cos)
              for s in CLOCKS]
        weighted = certify(es)
        if n == 3:
            need(F('-.012635879') < weighted[0] <= weighted[1] < F('-.012635878'),
                 'alias weighted bounds')
            alias = es
        else:
            need(all(a <= e <= f <= b for (a, b), (e, f) in zip(generic, es)),
                 'lag envelope vs exact lift')
        totals[n] = weighted
        checks['literal_clock_cases'] += len(CLOCKS)
    need(len(totals) == 54, 'literal coverage')
    need(checks['marked_orbits'] == 192 and checks['direct_pair_tests'] == 4096,
         'direct modular coverage')
    need(checks['phase_representatives'] == 7*6*(64+53*48), 'phase coverage')
    need(checks['dominant_lag_instances'] == 14*54*sum(CLOCKS), 'dominant coverage')
    need(checks['primitive_lag_instances'] == (62+53*46)*sum(CLOCKS),
         'incomplete primitive coverage')
    print(json.dumps({
        'status': 'PASS', 'exact_counts': checks, 'n': [3, 56], 's': list(CLOCKS),
        'primitive_orbit_checks': {'Q=49': [62, 154684, 126604],
                                   'Q>=343': [46, 150988, 124444]},
        'dominant': '-(1323/200) G(-3/s) in Hpp/(N m^2); zero real part',
        'energy_curvature_signs': ['-', '-', '+', '+', '-', '-'],
        'outward_integer_scale': 10**12,
        'energy_curvature_n3': list(map(outward, alias)),
        'energy_curvature_n_ge_4_envelope': list(map(outward, generic)),
        'weighted_quadratic_n3': outward(totals[3]),
        'weighted_quadratic_n_ge_4_envelope': outward(broad),
        'weighted_quadratic_n4_through_56': outward(
            (min(totals[n][0] for n in range(4, 57)), max(totals[n][1] for n in range(4, 57)))),
        'scope': 'Finite guards and constants only. Not a fixed-strength limit, '
                 'a whole-band estimate or a proof of the analytic norm lemma.',
        'self_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    }, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
