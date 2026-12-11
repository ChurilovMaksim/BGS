#!/usr/bin/env python3
"""Exact finite controls for a starting positive weight in the adaptive trace."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import json

from replay_native_adaptive_cutoff import (
    T, ID2, ZERO, abs_le, act, add, affine_grid, coeff_product, deck, dot,
    mm, mod, need, neg, root_reduce, sf, solve,
)

N = 3
Z2 = (0, 0, 0, 0)
WEIGHTS = (ZERO, (1, 0))
C = {
    ZERO: (2, 0, 0, 0),
    (9, 0): (-1, 0, 0, 0), (-9, 0): (3, 0, 0, 0),
    (0, 3): (2, 0, 0, 0),
    (0, -1): (0, 2, 0, 0), (-3, -1): (0, -1, 0, 0),
    (1, 0): (0, 0, 3, 0), (-2, 0): (0, 0, 2, 0),
    (1, -1): (0, 0, 0, -1), (-2, -1): (0, 0, 0, 2),
}


def h_coeff(L, mean_offset=1):
    # h(theta)=1+|2+e(L theta_1)+e(theta_2)|^2: strictly positive.
    q = {ZERO: 2, (L, 0): 1, (0, 1): 1}
    h = Counter({ZERO: mean_offset})
    for a, ka in q.items():
        for b, kb in q.items():
            h[add(a, neg(b))] += ka * kb
    need(h[ZERO] == mean_offset + 6, "positive weight integral")
    need(all(max(map(abs, a)) <= L and h[-a[0], -a[1]] == k
             for a, k in h.items()), "weight bandwidth and Hermitian symmetry")
    return h, q


def inf(v):
    return max(map(abs, v))


def check_modes():
    for n, A in C.items():
        need(abs_le(n[0], Q(n[1], 2), 9) and abs_le(n[0], Q(-n[1], 2), 9),
             "toy support in native frequency radius")
        for i, j in product(range(2), repeat=2):
            if A[2*i+j]:
                need(mod(add(n, act(T, WEIGHTS[j])), N) == WEIGHTS[i],
                     "matrix coefficient intertwines equivariant Fourier sectors")


def fourier_routes(m, L, h):
    # Direct, ordered paths, independent of fixed-point polynomial evaluation.
    # The affine impulse is inserted at the end of one period.
    v_amp = Counter()
    full_before_projection = Counter()
    integer_paths = pre_insertion_gt_old = 0
    mx_periodic = mx_preh = 0
    K = 10 + 3*N*L
    for ns in product(C, repeat=m):
        b, A = ZERO, ID2
        for n in ns:
            b, A = add(act(T, b), n), mm(C[n], A)
        if not (A[0] or A[3]):
            continue
        for w, c in h.items():
            d = sf(N, w)
            start = solve(deck(m), neg(add(b, d)))
            if any(x.denominator != 1 for x in start):
                continue
            start = tuple(map(int, start))
            v = start
            for n in ns:
                need(inf(v) <= 10+2*N*L, "impulse-closed periodic frequency cap")
                mx_periodic = max(mx_periodic, inf(v))
                v = add(act(T, v), n)
            need(add(v, d) == start and inf(v) <= K and inf(d) <= N*L,
                 "pre-weight endpoint and NL off-diagonal impulse")
            mx_preh = max(mx_preh, inf(v))
            integer_paths += 1
            if inf(v) > 10:
                pre_insertion_gt_old += 1
            for i, a in enumerate((A[0], A[3])):
                if not a:
                    continue
                need(inf(start) <= K and inf(v) <= K,
                     "both endpoint projections preserve large-cap trace")
                v_amp[start, v, i] += c*a
                if inf(start) <= 10 and inf(v) <= 10:
                    full_before_projection[start, v, i] += c*a
    equiv = sum(amp for (start, _, i), amp in v_amp.items()
                if mod(start, N) == WEIGHTS[i])
    old_equiv = sum(amp for (start, _, i), amp in full_before_projection.items()
                    if mod(start, N) == WEIGHTS[i])
    small = 2
    small_rest = [(inf(v0)<=small,inf(v1)<=small,a) for (v0,v1,i),a in v_amp.items()
                  if a and mod(v0,N)==WEIGHTS[i]]
    one_sided = sum(a!=b for a,b,_ in small_rest)
    small_sandwich = sum(x for a,b,x in small_rest if a and b)
    small_one_projection = sum(x for a,_,x in small_rest if a)
    small_other_projection = sum(x for _,b,x in small_rest if b)
    rank = sum(mod((i, j), N) == wt for i in range(-K, K+1)
               for j in range(-K, K+1) for wt in WEIGHTS)
    tr_hp = sum(h[(0, 0)] for i in range(-K, K+1)
                for j in range(-K, K+1) for wt in WEIGHTS if mod((i, j), N) == wt)
    need(tr_hp == h[ZERO]*rank, "weighted rank trace")
    return v_amp, dict(clock=m, bandwidth=L, cutoff=K, toy_rank=rank,
                      weighted_rank_trace=tr_hp,
                      integer_weighted_paths=integer_paths,
                      maximum_periodic_frequency=mx_periodic,
                      maximum_pre_weight_frequency=mx_preh,
                      pre_weight_endpoints_beyond_unweighted_cutoff=pre_insertion_gt_old,
                      small_test_box=small,
                      only_one_endpoint_in_small_test_box=one_sided,
                      small_sandwich_trace=small_sandwich,
                      small_outer_projection_only_trace=small_one_projection,
                      small_inner_projection_only_trace=small_other_projection,
                      equivariant_trace=equiv, trace_using_too_small_cutoff=old_equiv)


def fixed_controls():
    check_modes()
    checks = []
    for m in (1, 2, 3):
        F = coeff_product(C, m)
        for L in (1, 8):
            h, _ = h_coeff(L)
            amp, row = fourier_routes(m, L, h)
            total = Counter()
            grid_fibres = Counter()
            for ell in product(range(N), repeat=2):
                q, d, grid = affine_grid(m, N, ell)
                direct = Counter()
                for x in grid:
                    grid_fibres[mod(x, d)] += 1   # denominator d for theta=Nx
                    hp = Counter()
                    for w, c in h.items():
                        hp[dot(sf(N,w), x) % q] += c
                    cp = Counter()
                    for w, A in F.items():
                        for j, a in enumerate((A[0], A[3])):
                            cp[(dot(w, x)-d*dot(WEIGHTS[j],ell)) % q] += a
                    for a, c in hp.items():
                        for b, s in cp.items():
                            direct[(a+b) % q] += c*s
                Fourier = Counter()
                for (start, _, j), a in amp.items():
                    Fourier[(d*dot(add(start, neg(WEIGHTS[j])), ell)) % q] += d*a
                need(root_reduce(direct,q) == root_reduce(Fourier,q),
                     "weighted affine normalized fixed-point sums equal P H P Fourier traces")
                total.update(direct)
            need(len(grid_fibres) == d and set(grid_fibres.values()) == {N*N},
                 "all twists cover each theta with exactly N^2 lifts")
            scalar = d*N*N*row["equivariant_trace"]
            need(root_reduce(total,q) == root_reduce({0:scalar},q),
                 "twist average equals equivariant weighted trace with no spurious N^2")
            row["number_of_verified_twists"] = N*N
            row["size_of_deck"] = d
            checks.append(row)
    need(any(r["equivariant_trace"] != r["trace_using_too_small_cutoff"] for r in checks),
         "nonconstant weight makes the old cutoff actually wrong")
    need(any(r["small_sandwich_trace"] != r["small_outer_projection_only_trace"]
             and r["small_sandwich_trace"] != r["small_inner_projection_only_trace"]
             for r in checks),
         "finite toy records the need to keep track of both sandwich endpoints")
    return checks


def rank_controls():
    out = []
    for n,r,K,L in ((3,2,2,1),(3,3,4,8),(5,2,3,8)):
        charges = Counter(mod(tuple(sum(x[j] for x in z) for j in range(2)),n)
                          for z in product(tuple(product(range(n),repeat=2)),repeat=r))
        need(set(charges.values()) == {n**(2*r-2)}, "uniform equivariant tensor fiber")
        h,_ = h_coeff(L)
        tr = sum(h[ZERO]*charges[mod(v,n)] for v in product(range(-K,K+1),repeat=2))
        D = (2*K+1)**2*n**(2*r-2)
        need(tr == h[ZERO]*D, "exact weighted tensor rank")
        out.append(dict(N=n,r=r,K=K,frequency_bandwidth=L,D_K=D,integral_h=h[ZERO], trace=tr))
    return out


def fejer_controls():
    # Coordinates are (theta-frequency, abstract tensor direction). The two
    # marked constant permutation directions are fixed but are not inserted
    # in the observed trace; their mass is recovered by positivity.
    states = {(f,j) for f in range(-4,5) for j in range(3)}
    fixed = {(0,0),(0,1)}
    P = {(f,j) for (f,j) in states if abs(f)<=2}
    h,g = h_coeff(1)
    U = {v:v for v in fixed}
    cycles = (
        [(f,0) for f in (-4,-3,-2,-1,1,2,3,4)],
        [(f,1) for f in (2,1,-1,-2,3,4,-3,-4)],
        [(f,2) for f in (-4,-2,-1,0,1,2,4,3,-3)],
    )
    for cycle in cycles:
        for i,v in enumerate(cycle):
            U[v]=cycle[(i+1)%len(cycle)]
    need(set(U)==set(U.values())==states, "finite toy unitary permutation")
    need(any(U[v] not in P for v in P), "projection does not commute with the unitary")

    def H(v,w):
        return h[(v[0]-w[0],0)] if v[1]==w[1] else 0

    rows = []
    for M in (1, 2, 3, 6, 9):
        # Trace (PHP) F_M(U) computed once from clock moments, and once from
        # its Gram representation plus the factorization h=1+|g|^2.
        layers = [0]*(M+1)
        diagonal_h_only = [0]*(M+1)
        vectors = {v:Counter() for v in states}
        for v in P:
            w = v
            for m in range(M+1):
                vectors[w][v] += 1
                if w in P:
                    layers[m] += H(v,w)
                if v == w:
                    diagonal_h_only[m] += h[ZERO]
                w = U[w]
        expansion = layers[0] + 2*sum(Q(M+1-m,M+1)*layers[m] for m in range(1,M+1))
        positive = perm = 0
        for output, coeff in vectors.items():
            hv = Counter()
            for (f,j), a in coeff.items():
                for (x,y), z in g.items():
                    hv[f+x,y,j] += a*z
            local = sum(a*a for a in coeff.values())+sum(a*a for a in hv.values())
            need(local == sum(a*b*H(v,w) for v,a in coeff.items() for w,b in coeff.items()),
                 "positive local quadratic form from exact squares")
            positive += local
            if output in fixed:
                need(local == (M+1)**2*h[ZERO], "one hidden fixed constant contributes mean h")
                perm += local
        lower = (M+1)*len(fixed)*h[ZERO]
        need(layers[0] == h[ZERO]*len(P), "zeroth-weighted trace uses the weighted rank")
        need(Q(positive,M+1) == expansion >= lower == Q(perm,M+1),
             "weighted Fejer trace and local fixed-permutation lower bound")
        need(any(a!=b for a,b in zip(layers,diagonal_h_only)),
             "nonconstant h genuinely contributes to clock traces")
        rows.append(dict(M=M, integral_h=h[ZERO], clock_traces=layers,
                         clock_traces_if_h_replaced_by_mean=diagonal_h_only,
                         positive_trace=str(expansion),
                         invariant_lower=lower, hidden_fixed_directions=len(fixed)))
    return rows


if __name__ == "__main__":
    print(json.dumps(dict(
        scope="Finite exact integer, rational and cyclotomic checks, not a native analytic or long-clock limit.",
        fixed_point_and_sandwich_controls=fixed_controls(),
        equivariant_weighted_tensor_rank=rank_controls(),
        weighted_Fejer_positivity=fejer_controls(),
    ), indent=2, sort_keys=True))
