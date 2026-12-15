#!/usr/bin/env python3
"""Finite guards for killed adjoint propagation, not a large-N test.

Use the actual pinned U at tau=1e-80; all mask comparisons below concern
the same operator. Integer checks concern individual exact ordered paths.
"""
from itertools import product
from math import ceil

import mpmath as mp
from replay_native_pinned_cayley_pair_probe import native


def require(ok, *msg):
    if not ok:
        raise ArithmeticError(msg)


def sq(A):
    return mp.fsum(abs(x)**2 for x in A)


def trace(A):
    return mp.fsum(A[j, j] for j in range(A.rows))


def center(x, n):
    h = n//2
    return (x+h) % n-h


def wide(q, p):
    return (q != 0 or p != 0) and (9*p*p <= 8*q*q or 9*q*q <= 2*p*p)


def flight(v):
    q, p = v
    return 3*q+2*p, 4*q+3*p


def fixture(n):
    tau = mp.mpf("1e-80")
    K, M = native(n, tau)
    U = K*M
    require(mp.mpf("1e-81") < mp.sqrt(sq(U-M)) < mp.mpf("1e-77"), "literal kick", n)
    I = mp.eye(n)
    pairs = [(x, y) for x in range(n) for y in range(n) if x != y]
    h = n//2
    labels = [(q, p) for q in range(-h, h+1) for p in range(-h, h+1) if p]
    require(len(pairs) == len(labels) == n*(n-1), "off-diagonal rank", n)
    d = len(labels)
    root = [mp.exp(mp.pi*mp.j*k/n) for k in range(2*n)]
    # The e(q(x+p/2)/N) sign must use non-reduced p/2.
    ss = [ [ (x, j, root[q*(2*x+p) % (2*n)]/mp.sqrt(n))
             for j, (x, y) in enumerate(pairs) if (x+p-y) % n == 0 ]
           for q, p in labels ]
    W = mp.matrix(d)
    for i, entries in enumerate(ss):
        for _, j, value in entries:
            W[j, i] = value
    H = mp.matrix(d)
    for i, (x, y) in enumerate(pairs):
        for j, (a, b) in enumerate(pairs):
            H[i, j] = U[x, a]*mp.conj(U[y, b])
    # Independent formula in Weyl coordinates (two Fourier sums).
    L = mp.matrix(d)
    for i, (_, p) in enumerate(labels):
        for j, (_, c) in enumerate(labels):
            L[i, j] = mp.fsum(mp.conj(a)*b*U[x, y]*mp.conj(U[(x+p)%n, (y+c)%n])
                              for x, _, a in ss[i] for y, _, b in ss[j])
    errs = [mp.sqrt(sq(U.H*U-I)), mp.sqrt(sq(W.H*W-mp.eye(d))),
            mp.sqrt(sq(W.H*H*W-L))]
    pH, pL = [mp.eye(d), H], [mp.eye(d), L]
    for _ in range(2, 5):
        pH.append(pH[-1]*H)
        pL.append(pL[-1]*L)
        errs.append(mp.sqrt(sq(W.H*pH[-1]*W-pL[-1])))

    ec = [int(wide(q, p)) for q, p in labels]
    require(0 < sum(ec) < d, "nontrivial cone", n)
    C = mp.matrix([[(1-ec[i])*L[i, j]*(1-ec[j]) for j in range(d)] for i in range(d)])
    cm = C
    diff = mp.mpf(0)
    for m in range(2, 7 if n == 5 else 5):
        cm = cm*C
        power = pL[m] if m <= 4 else pL[4]*pL[m-4]
        phys = pH[m] if m <= 4 else pH[4]*pH[m-4]
        removed_once = mp.fsum(power[i, i] for i in range(d) if ec[i])
        root_kept = mp.fsum(power[i, i] for i in range(d) if not ec[i])
        killed_at_each = trace(cm)
        errs.append(abs(removed_once - (trace(phys)-root_kept)))
        diff = max(diff, abs(root_kept-killed_at_each))

    # Compute q_s in two ways. The nonnegative correlation is
    # Tr(E H^s E H*^s)/rank E, not |Tr E H^s|^2/rank E.
    E = mp.diag(ec)
    Ep = W*E*W.H
    moments = {}
    for j in (1, 2, 3, 4):
        q = sq(E*pL[j]*E)/sum(ec)
        corr = trace(Ep*pH[j]*Ep*pH[j].H)/sum(ec)
        errs.append(abs(q-corr))
        moments[j] = q
    for k, l in ((1, 3), (2, 2), (3, 4)):
        subtotal = mp.fsum(pL[k][i, j]*pL[l][j, i]
                           for i in range(d) if ec[i] for j in range(d))
        errs.append(abs(subtotal-mp.fsum(pL[k+l][i, i] for i in range(d) if ec[i]))
                    if k+l <= 4 else abs(subtotal-trace(E*pL[k]*pL[l])))
        aterms = [pL[k][i, j]*pL[l][j, i]
                  for i in range(d) if ec[i] for j in range(d) if ec[j]]
        modes = mp.fsum(abs(t) for t in aterms)
        masked = abs(mp.fsum(t*root[7*j % (2*n)] for j, t in enumerate(aterms)))
        require(masked <= modes+mp.eps and
                modes <= sum(ec)*mp.sqrt(moments[k]*moments[l])+10*mp.eps,
                "two-ended masks, Cauchy", n, k, l)
        errs.append(abs(mp.fsum(aterms)-trace(E*pL[k]*E*pL[l])))

    # Two-sided Fourier Parseval, including cross powers and nontrivial
    # complex scalar masks at endpoints. Reevaluate the masked HS pairing
    # in the physical pair basis via the normalized Weyl coordinates.
    es = [mp.mpc(1, (q+p) % 3)/3 if ec[i] else 0
          for i, (q, p) in enumerate(labels)]
    fs = [mp.mpc(2, (2*q-p) % 5)/6 if (q-p) % 3 else 0 for q, p in labels]
    for k, l in ((1, 1), (2, 3), (3, 4)):
        X, Y = (mp.matrix([[es[i]*pL[j][i, o]*fs[o] for o in range(d)]
                           for i in range(d)]) for j in (k, l))
        xl = mp.fsum(mp.conj(a)*b for a, b in zip(X, Y))
        xp, yp = W*X*W.H, W*Y*W.H
        direct = mp.fsum(mp.conj(a)*b for a, b in zip(xp, yp))
        errs.append(abs(direct-xl))
    require(max(errs) < mp.mpf("1e-112"), "literal matrix", n, max(errs))
    print("literal N", n, "rank Q/E", d, sum(ec), "identity max",
          mp.nstr(max(errs), 4), "root vs repeated kill gap", mp.nstr(diff, 8), flush=True)

    return diff


def exact_paths():
    # The same literal Fourier symbol has nonzero shift terms (0,+/-1)
    # and a nonzero modulation term (7,0). N is very large here so all
    # fixture word lengths fit the true logarithmic Taylor cutoff.
    n = 10**20+1
    ln_cap = 47  # ceil(log(10^20+1))
    require(ln_cap == int(mp.ceil(mp.log(n))), "integer log fixture")
    R = 10
    j = 0
    while 50*(R+ln_cap)*6**(j+1) <= n:
        j += 1
    require(j >= 3, "three legitimate logarithmic clocks")
    sign_cut = lambda p: int(p != 0)
    residue_cut = lambda p: int(p % n != 0)

    def comm(m, v):
        q, p = m
        x, y = v
        sigma = q*y-p*x
        require(sigma % n != 0, "nonzero sine factor", m, v)
        return sigma % (2*n)

    def run(start, words):
        v = fv = start
        keep = sign_cut(v[1])
        finite_keep = residue_cut(fv[1])
        strict_keep = keep
        factors = 0
        reached_zero_inside = False
        for seq in words:
            # Uses only the conservative constant contribution to D(v).
            require(9*len(seq) <= ln_cap, "Taylor truncation", seq)
            v = flight(v)
            fv = tuple(center(x, n) for x in flight(fv))
            require(v == fv, "no winding after flight", v)
            for m in seq:
                require(comm(m, v) == comm(m, fv), "equal sine phases")
                v = tuple(x+y for x, y in zip(v, m))
                fv = tuple(center(x+y, n) for x, y in zip(fv, m))
                require(v == fv, "no insertion winding", v)
                strict_keep *= sign_cut(v[1])
                reached_zero_inside |= not v[1]
                factors += 1
            keep *= sign_cut(v[1])
            finite_keep *= residue_cut(fv[1])
        require(keep == finite_keep, "equal whole-step masks")
        return keep, strict_keep, reached_zero_inside, factors

    # Start on the cone (0,1); bare arrives at (2,3). Three actual
    # negative shift insertions hit the shift-zero plane; a fourth
    # insertion exits. An internal selector would wrongly delete it.
    down, up = (0, -1), (0, 1)
    a = run((0, 1), [(down,)*3+(up,), (), ()])
    b = run((0, 1), [(down,)*3, (up,), ()])
    require(a == (1, 0, True, 4) and b == (0, 0, True, 4),
            "interior crossing vs endpoint deletion", a, b)
    retained = insertion_factors = 0
    for v in product(range(-R, R+1), repeat=2):
        if not v[1] or not wide(*v):
            continue
        # Perturb one of the first three flights by a genuine ±1 shift,
        # when both infinitesimal factors and endpoint selection survive.
        for j0, step in product(range(3), (up, down)):
            x = v
            good = True
            for j1 in range(3):
                x = flight(x)
                if j1 == j0:
                    if x[0] % n == 0:
                        good = False
                        break
                    x = x[0], x[1]+step[1]
                if not x[1]:
                    good = False
                    break
            if good:
                keep, _, _, ct = run(v, [(step,) if j1 == j0 else () for j1 in range(3)])
                require(keep == 1, "retained sample")
                retained += 1
                insertion_factors += ct
    checked = 0
    for v in product(range(-32, 33), repeat=2):
        if not v[1] or not wide(*v):
            continue
        x = v
        killed = False
        for _ in range(12):
            x = flight(x)
            killed |= not x[1]
            require(not (wide(*x) and not killed), "bare cover returned", v, x)
            checked += 1
    # Finite-wrap countercheck: there IS a bare modular return at lag
    # greater than zero along a surviving cone orbit (search directly).
    wrapped_return = None
    for n_small in (3, 5, 7, 9, 15):
        for v in product(range(-(n_small//2), n_small//2+1), repeat=2):
            if not v[1] or not wide(*v):
                continue
            x = v
            for j0 in range(1, 2*n_small*n_small):
                x = tuple(center(t, n_small) for t in flight(x))
                if not x[1]:
                    break
                if x == v:
                    wrapped_return = n_small, v, j0
                    break
            if wrapped_return:
                break
        if wrapped_return:
            break
    require(wrapped_return is not None, "scope: wrapped return witness")
    print("exact genuine no-wrap paths", retained+1, "accepted insertion factors",
          insertion_factors+4, "bare nonreturn checks", checked,
          "endpoint-crossing fixtures 2; finite wrapped witness", wrapped_return)


def main():
    mp.mp.dps = 132
    exact_paths()
    diffs = [fixture(n) for n in (3, 5, 9)]
    require(max(diffs) > mp.mpf("0.1"), "root-only distinction")
    print("PASS: finite literal-kick identities and lift checks, not a band estimate.")


if __name__ == "__main__":
    main()
