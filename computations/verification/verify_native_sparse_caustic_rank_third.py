#!/usr/bin/env python3
"""BGS-TRACE-2016 finite controls: exact p-adic graph directions, cut-rank
moments and circle wrap, Schur and indefinite inertia numerics. No finite
run establishes the asymptotic native stationary phase or factorial law."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import defaultdict
from fractions import Fraction as F
import json
import math

import numpy as np


def val(x, p, k):
    v = 0
    while v < k and x % p == 0:
        x //= p
        v += 1
    return v


def root_controls():
    squares = permutations = 0
    for p, cap in ((5, 6), (7, 5), (41, 3)):
        for s in range(cap+1):
            q, stride = p**s, p**((s+1)//2)
            # All right hand sides, including nonsquares, zero discriminant,
            # and highly divisible perfect squares. Including an affine shift
            # tests transports of the two allowed classes on the circle.
            groups = defaultdict(set)
            for x in range(q):
                groups[((2*x+3)**2+11) % q].add(x % stride)
            assert all(len(v) <= 2 for v in groups.values())
            assert sum(len(v) for v in groups.values()) >= 1
            squares += q
            for r, k, ab, z in ((1, 1, 1, 0), (1, 2, 3, 5), (2, -1, 3, -4)):
                assert p != 2 and k*ab % p
                out = {((k*(p**r*w-z))**2-4*ab*k*w) % q for w in range(q)}
                assert len(out) == q
                permutations += q
    return squares, permutations


def graph(p, n, t, a, b, kap, deeper=False):
    """Classify actual tooth PAIRS from the exact un-divided derivative
    polynomial, not pre-generated row/column residue patterns."""
    T = t*p**(n-1)
    g = defaultdict(list)
    checked = 0
    for r in range(n):
        if deeper and r == 0:
            continue
        pr, m = p**r, n-r
        for v in range(T//pr):
            l1 = pr*v
            for l in range(T):
                d = l-l1
                mid = a*b-kap*d
                pol = (b*pr, mid, a*kap*v)
                e = min(val(x, p, n) for x in pol)
                checked += 1
                if e >= m-1:
                    tag = (r, 'terminal', m-1, 0)
                elif e < r:
                    if mid//p**e % p == 0:
                        assert pol[2]//p**e % p
                        continue
                    tag = (r, 'simple', e, 0)
                else:
                    assert e == r and v % pr == 0 and mid % pr == 0
                    M = n-2*r
                    A, B, C = (c//pr for c in pol)
                    delta = B*B-4*A*C
                    assert delta == (mid//pr)**2-4*b*a*kap*(v//pr)
                    s = min(val(delta,p,n), 2*M//3)
                    tag = (r, 'cubic', r, s)
                g[tag].append((l,l1))
    return T, g, checked


def graph_checks(p, n, t, a, b, kap, deeper=False):
    T, gs, count = graph(p,n,t,a,b,kap,deeper)
    rows = dig = 0
    for (r, typ, e, s), edges in gs.items():
        step = p**e
        A2 = step**2*p**s
        assert T % A2 == 0 and A2 >= 1
        L, L1 = np.array(edges, dtype=np.int64).T
        assert np.all((kap*L-a*b) % step == 0)
        assert np.all(L1 % p**(r+e) == 0)
        rem = np.bincount((L-L1) % T, minlength=T)
        assert np.max(rem)*A2 <= T
        dig += T
        sr, sc = step*p**((s+1)//2), p**(r+e)*p**((s+1)//2)
        assert T % sr == T % sc == 0
        # Directly index by the opposite endpoint, preserving both orientations.
        rc = defaultdict(set); cc = defaultdict(set); ccstrong = defaultdict(set)
        for l,v in edges:
            rc[v].add(l % sr); cc[l].add(v % sc)
            if r > 0 and typ == 'cubic':
                ccstrong[l].add(v % p**(2*r+s))
        assert max(map(len, rc.values())) <= (2 if typ=='cubic' else 1)
        assert max(map(len, cc.values())) <= (2 if typ=='cubic' and r==0 else 1)
        assert all(len(v) == 1 for v in ccstrong.values())
        rows += len(rc)+len(cc)
        # Exact, cubed version of A / p^(r+2e) <= N^(1/3).
        assert A2**3 <= p**(2*n+6*(r+2*e))
    return T, gs, count, rows, dig


def dyads(T,j):
    dist = np.abs(np.arange(T)-j)
    off = 1+np.minimum(dist,T-dist)
    return {2**b:np.nonzero((off>=2**b)&(off<2**(b+1)))[0]
            for b in range(int(math.log2(max(off)))+1)}


def cut_controls(p,n,T,gs):
    """Check all cut-box ranks via an UPPER rank certificate independent
    of numeric low-rank thresholds. Direct small singular values separately."""
    E = [dyads(T,j) for j in range(T)]
    totals = numeric = exceptional = 0
    for (r,typ,e,s), edges in gs.items():
        A2 = p**(2*e+s)
        A = math.sqrt(A2)
        adj = np.zeros((T,T),dtype=bool)
        L,L1 = np.array(edges,dtype=int).T
        adj[L,L1] = True
        vals = defaultdict(list)
        for j in range(T):
            ds = E[j]
            for X,rr in ds.items():
                for Y,cc in ds.items():
                    sub = adj[np.ix_(rr,cc)]
                    ed = int(np.sum(sub))
                    R = min(int(np.any(sub,axis=1).sum()),int(np.any(sub,axis=0).sum()))
                    assert R <= 2*min(X,Y)
                    assert R <= 2+2*math.sqrt(X*Y/p**(r+2*e))+1e-12
                    vals[X,Y].append((ed,R))
                    if j in (0,T//3,T-1) and ed and len(rr)*len(cc) < 225:
                        # Positive envelope maximizes absolute row/column sums;
                        # complex sinusoidal phases provide an unrelated matrix
                        # with the same support for the rank/Schur comparisons.
                        ph = np.exp(2j*np.pi*(rr[:,None]+1)*(cc[None,:]+2)/(T+3))
                        B = sub*ph*math.sqrt(A/(X*Y))
                        op = np.linalg.norm(B,2)
                        actual = np.linalg.matrix_rank(B, tol=1e-9)
                        assert actual <= R
                        assert op**2 <= abs(B).sum(axis=0).max()*abs(B).sum(axis=1).max()+1.e-9
                        # Two arcs and at most two residue classes per fixed partner.
                        assert op**2 <= 16*(3+A/(X*Y))+1e-9
                        numeric += 1
        for (X,Y), pairs in vals.items():
            es,rs = zip(*pairs)
            assert len(rs)==T
            assert sum(es)*A2 <= 4*T*X*Y
            assert sum(i**3 for i in rs)*A2 <= 16*T*(X*Y)**2
            # Threshold XY/A<=s0: the required third-rank consequence, not
            # just unweighted cube comparisons inside a large spectral block.
            for s0 in (F(1,4),F(1),F(2),F(5)):
                if (X*Y)**2 <= s0*s0*A2:
                    assert sum(i**3 for i in rs) <= 16*T*s0*s0
                    exceptional += 1
            totals += len(rs)
    return totals,numeric,exceptional


def inertia_native_41():
    """True native bare dilation (sqrt(2)=17 mod 41) and a bounded pair
    of unit Weyls. Compare dense inertia with arbitrary dyad removal and
    its exact rank bound; no scalar toy replaces the indefinite pencil."""
    N, T, lam = 41, 5, (3+2*17)%41
    I = np.eye(N,dtype=complex)
    M = np.zeros_like(I)
    for x in range(N): M[lam*x % N,x] = 1
    W = np.zeros_like(I)
    for x in range(N): W[(x+1)%N,x] = np.exp(2j*np.pi*(x%N)/N)
    A = (W+W.conj().T)/2
    basis = []; labels = []; seen = set()
    for x in range(N):
        if x in seen: continue
        cyc = []; z=x
        while z not in seen:
            seen.add(z); cyc.append(z); z=lam*z%N
        h=len(cyc)
        for v in range(h):
            f=np.zeros(N,complex); f[cyc]=np.exp(-2j*np.pi*v*np.arange(h)/h)/math.sqrt(h)
            basis.append(f); labels.append(v*(T//h))
    S = np.array(basis).T; labels=np.array(labels)
    assert np.max(abs(S.conj().T@M@S-np.diag(np.exp(2j*np.pi*labels/T)))) < 1e-12
    a,ua=np.linalg.eigh(A)
    changed=checked=0
    for u in (1., 8., 20., 45.):
        # ||Nt A/2|| <= u/(2N) < pi/2.
        tan = (ua*np.tan(u*a/(2*N)))@ua.conj().T
        for j in range(T):
            for sign in (-1,1):
                theta=2*np.pi*(j/T+sign*.2/N)
                d=np.tan((theta-2*np.pi*labels/T)/2)
                weight=1/np.sqrt(abs(d))
                J=np.diag(np.sign(d))
                B=(weight[:,None]*(S.conj().T@tan@S))*weight[None,:]
                target=np.count_nonzero(np.linalg.eigvalsh(J-B)<0)
                src=np.count_nonzero(d<0)
                changed += int(abs(target-src)>0)
                # Select all cuts within a circular radius and its orthogonal
                # complement. A genuinely nonnormal rectangular cross-piece
                # is always restored with its adjoint.
                for radius in (0,1):
                    delta=np.abs(labels-j)
                    mask=np.minimum(delta,T-delta)<=radius
                    rem=B.copy(); rem[~mask,:]=0; rem[:,~mask]=0
                    rest=B-rem
                    m=np.count_nonzero(np.linalg.eigvalsh(J-rest)<0)
                    assert abs(target-m) <= np.linalg.matrix_rank(rem,tol=1.e-9)
                    if np.linalg.norm(rest,2) < 1-1.e-8:
                        assert m==src and abs(target-src)<=np.linalg.matrix_rank(rem,tol=1.e-9)
                    checked += 1
    assert changed>0
    return checked,changed


def main():
    squares,perms=root_controls()
    counts=rows=diags=classes=cuts=numeric=exceptional=0
    for p,n,t,a,b,kap,deep in [
        (5,3,2,1,1,1,False),(7,3,2,2,-1,3,False),
        (5,4,2,2,1,3,False),(5,5,1,1,2,-1,True),
        (41,2,5,1,1,1,False),(41,3,5,2,-1,3,True)]:
        T,gs,ct,rc,dc=graph_checks(p,n,t,a,b,kap,deep)
        counts+=ct; rows+=rc; diags+=dc; classes+=len(gs)
        if T<=100:
            x,y,z = cut_controls(p,n,T,gs);cuts+=x;numeric+=y;exceptional+=z
    true,changed=inertia_native_41()
    # Adverse graph: entrywise small is not an operator norm estimate.
    for h in (4,8,16):
        dense=np.ones((h,h))/h; matching=np.eye(h)/h
        assert abs(np.linalg.norm(dense,2)-1)<1e-12
        assert abs(np.linalg.norm(matching,2)-1/h)<1e-12
    print(json.dumps({"square_root_residues":squares,"source_polynomial_permutation_values":perms,
          "classified_tooth_pairs":counts,"graph_classes":classes,
          "fixed_row_column_audits":rows,"fixed_gap_class_audits":diags,
          "cut_box_rank_certificates":cuts,"complex_schur_numerics":numeric,
          "exceptional_box_thresholds":exceptional,"true_41_cut_rank_tests":true,
          "true_41_nontrivial_cut_inertias":changed,"scope":"finite controls only"},sort_keys=True))


if __name__ == "__main__":
    main()
