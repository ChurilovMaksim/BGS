#!/usr/bin/env python3
"""Finite adaptive Fourier cutoff, periodic force and Fejer arithmetic."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations, product
from math import ceil, factorial
from random import Random
import json


T=(3,2,4,3)
I=(1,0,0,1)
ID2=(1,0,0,1)
ZERO=(0,0)
MODES=((0,0),(9,0),(-9,0),(8,1),(-8,-1),(0,1),(0,-1))


def need(v,what):
    if not v:
        raise ArithmeticError(what)


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def neg(a):
    return -a[0],-a[1]


def sf(x,a):
    return x*a[0],x*a[1]


def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]


def mod(a,n):
    return a[0]%n,a[1]%n


def act(A,v):
    a,b,c,d=A
    return a*v[0]+b*v[1],c*v[0]+d*v[1]


def mm(A,B):
    a,b,c,d=A
    e,f,g,h=B
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h


def plus_matrix(A,B):
    return tuple(a+b for a,b in zip(A,B))


def trp(A):
    a,b,c,d=A
    return a,c,b,d


def trace(A):
    return A[0]+A[3]


def det(A):
    a,b,c,d=A
    return a*d-b*c


def adj(A):
    a,b,c,d=A
    return d,-b,-c,a


@lru_cache(maxsize=None)
def power(m):
    if not m:
        return I
    q=power(m//2)
    q=mm(q,q)
    return mm(T,q) if m%2 else q


def deck(m):
    a,b,c,d=power(m)
    return a-1,b,c,d-1


def solve(D,v):
    u,w=act(adj(D),v)
    detD=det(D)
    return Q(u,detD),Q(w,detD)


def sign(x):
    return int(x>0)-int(x<0)


def sign2(a,b):
    u,v=sign(a),sign(b)
    if not u:
        return v
    if not v or u==v:
        return u
    return u*sign(a*a-2*b*b)


def abs_le(a,b,U):
    return sign2(U-a,-b)>=0 and sign2(U+a,b)>=0


def periodic_solution(n):
    w=ZERO
    for a in n:
        w=add(act(T,w),a)
    return solve(deck(len(n)),neg(w))


def check_periodic(n,J):
    v=periodic_solution(n)
    v0=v
    mx=Q(0)
    for a in n:
        # Stable and unstable projections from the exact periodized Green
        # solution. Each forcing mode has |u|,|s|≤9J.
        need(abs_le(a[0],Q(a[1],2),9*J)
             and abs_le(a[0],Q(-a[1],2),9*J),"exact eigen-coordinate force bounds")
        need(abs_le(v[0],v[1]/2,Q(9,4)*J)
             and abs_le(v[0],-v[1]/2,Q(45,4)*J),"uniform periodic Dirichlet bounds")
        mx=max(mx,*map(abs,v))
        need(mx<=10*J,"uniform native integer-frequency cutoff")
        v=add(act(T,v),a)
    need(v==v0,"periodic lift closes exactly")
    return mx,all(x.denominator==1 for x in v0)


def periodic_controls():
    tests=0
    integral=0
    mx=Q(0)
    for J in (1,3):
        F=[sf(J,a) for a in MODES]
        for m in range(1,6):
            for word in product(F,repeat=m):
                z,b=check_periodic(word,J)
                mx=max(mx,z/J)
                tests+=1
                integral+=b
    rng=Random(2026)
    long=[]
    for m in (8,21,50,100):
        g=Q(0)
        for J in (1,7):
            F=[sf(J,a) for a in MODES]
            for i in range(50):
                n=tuple(rng.choice(F) for _ in range(m))
                z,b=check_periodic(n,J)
                g=max(g,z/J)
                tests+=1
                integral+=b
        long.append(dict(clock=m,maximum_observed_frequency_over_J=str(g)))
    return dict(periodic_forcing_words_tested=tests,
                integer_periodic_frequency_walks=integral,
                maximum_small_clock_frequency_over_J=str(mx),
                longer_clock_controls=long,
                generic_cutoff_factor=20,native_sharper_cutoff_factor=10)


def adaptive_arithmetic():
    fixtures=[]
    # These are upper-bound checks, not a numerically simulated real flow.
    for N,M,r,A in ((3,2,1,1),(11,50,2,2),(97,500,4,3),
                    (10**40+3,10**20+1,2,2),(10**82+1,10**20+3,4,1),
                    (10**82+3,10**60+1,8,4)):
        tau=Q(1,10**80)
        X=M*N+2
        s=(X-1).bit_length()
        need(2**(s-1)<X<=2**s,"exact ceiling of the binary logarithm")
        L=4*r*tau*N
        J=2*max(8,ceil(12*r*tau*N),(A+2*r+1)*s+12)
        K=20*J
        need(J%2==0 and J>=16 and J+1>=6*L,"single tensor-adjoint Taylor cutoff")
        need(J**2<=2**(J//2) and 2*M<=2**J,
             "prefactor and full-product error bounds")
        # epsilon=2^-J; e<3 and J+1≥6Λ give a Taylor and geometric-tail bound.
        # Norm telescoping contributes at most 2M·epsilon when M·epsilon≤1/2.
        need(2*M*N**(2*r)*(1+(2*K+1)**2)*X**A<=2**J,
             "entire normalized twisted flat trace and diagonal cutoff error at most X^-A")
        fixtures.append(dict(N=N,M=M,tensor_r=r,target_power=A,ceil_log2_X=s,J=J,K=K,
                             pure_trace_rank=(2*K+1)**2*N**(2*r),
                             equivariant_rank=(2*K+1)**2*N**(2*r-2)))
    return fixtures


def coefficients():
    return {
        (0,0):(1,2,-1,1), (9,0):(2,-1,3,0), (-9,0):(0,1,1,-1),
        (8,1):(1,-2,0,2), (-8,-1):(2,3,-2,1),
        (0,1):(2,0,1,-2), (0,-1):(1,2,0,-1),
    }


def coeff_product(C,m):
    out={ZERO:ID2}
    for i in range(m):
        nex={}
        for q,A in out.items():
            for n,B in C.items():
                k=add(q,act(power(i),n))
                nex[k]=plus_matrix(nex.get(k,(0,0,0,0)),mm(A,B))
        out={q:A for q,A in nex.items() if any(A)}
    return out


def root_reduce(p,q):
    coeff=[0]*q
    for j,k in p.items():
        coeff[j%q]+=k
    return monic_div(coeff,cyclotomic(q))[1]


def monic_div(a,b):
    a=a[:]
    d=len(b)-1
    need(b[-1]==1,"monic exact Fourier divider")
    Qp=[0]*max(0,len(a)-d)
    for j in range(len(a)-1,d-1,-1):
        a0=a[j]
        Qp[j-d]=a0
        if a0:
            for i,c in enumerate(b):
                a[i+j-d]-=a0*c
    while Qp and not Qp[-1]:
        Qp.pop()
    while a and not a[-1]:
        a.pop()
    return Qp,a


@lru_cache(maxsize=None)
def cyclotomic(n):
    p=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:
            p,r=monic_div(p,cyclotomic(d))
            need(not r,"integer exact cyclotomic division")
    return p


def affine_grid(m,n,ell):
    D=trp(deck(m))
    d=-det(D)
    need(d>0,"positive normalized fixed-point cardinality")
    aa=adj(D)
    gens=(mod(act(aa,(1,0)),d),mod(act(aa,(0,1)),d))
    seen={ZERO}
    grid=[ZERO]
    for x in grid:
        for a in gens:
            y=mod(add(x,a),d)
            if y not in seen:
                seen.add(y)
                grid.append(y)
    need(len(grid)==d,"fixed point grid cardinality")
    q=n*d
    x0=act(aa,ell)
    lifted=[mod(add(x0,sf(n,x)),q) for x in grid]
    need(all(mod(add(act(D,u),sf(d,ell)),q)==ZERO for u in lifted),
         "correct affine twist sign in normalized fixed point set")
    return q,d,lifted


def matrix_flat_controls():
    C=coefficients()
    K=10
    trials=[]
    for m in range(1,6):
        Fourier=coeff_product(C,m)
        diagonal={}
        for w,A in Fourier.items():
            v=solve(deck(m),neg(w))
            if all(x.denominator==1 for x in v):
                v=tuple(map(int,v))
                need(max(map(abs,v))<=K,"matrix-valued polynomial true Fourier cutoff")
                diagonal[v]=trace(A)
        direct=Counter()
        integer_paths=0
        for ns in product(C,repeat=m):
            v=periodic_solution(ns)
            if not all(x.denominator==1 for x in v):
                continue
            start=tuple(map(int,v))
            v=start
            A=ID2
            for n in ns:
                need(max(map(abs,v))<=K,"all intermediate integer frequencies remain in the cutoff")
                v=add(act(T,v),n)
                A=mm(C[n],A)
            need(v==start,"matrix path periodic closure")
            direct[start]+=trace(A)
            integer_paths+=1
        need({v:a for v,a in diagonal.items() if a}=={v:a for v,a in direct.items() if a},
             "direct matrix path aggregation equals Fourier diagonal evaluation")
        twist_checks=0
        if m<=3:
            n=3
            for ell in ((0,0),(1,2),(2,0)):
                Qn,d,grid=affine_grid(m,n,ell)
                F=Counter()
                for x in grid:
                    for w,A in Fourier.items():
                        F[dot(w,x)%Qn]+=trace(A)
                B=Counter()
                for v,a in diagonal.items():
                    B[(d*dot(v,ell))%Qn]+=d*a
                need(root_reduce(F,Qn)==root_reduce(B,Qn),
                     "normalized affine periodic trace equals finite diagonal trace with exactly the translation phase")
                twist_checks+=1
        trials.append(dict(clock=m,fixed_cutoff=K,closed_integer_matrix_paths=integer_paths,
                           global_product_Fourier_radius=max(max(map(abs,x)) for x in Fourier),
                           nonzero_diagonal_blocks=sum(a!=0 for a in direct.values()),
                           exact_affine_fixed_point_trace_checks=twist_checks))
    return trials


def equivariant_and_fejer():
    ranks=[]
    for N,r in ((3,1),(3,2),(3,3),(5,3)):
        freq=list(product(range(N),repeat=2))
        C=Counter((sum(v[0] for v in ns)%N,sum(v[1] for v in ns)%N)
                  for ns in product(freq,repeat=r))
        need(len(C)==N*N and set(C.values())=={N**(2*(r-1))},
             "equivariant Fourier fiber rank without an N² loss")
        permutations_act={tuple(pi) for pi in permutations(range(r))}
        need(N>=r and len(permutations_act)==factorial(r),
             "permutation commutant operators are independent on an r-distinct tensor")
        ranks.append(dict(N=N,tensor_r=r,equivariant_fiber_dimension=N**(2*r-2),
                          independent_permutation_constants=factorial(r)))

    # Unit permutation toy: first 6 basis elements invariant, others on
    # cycles of lengths 3, 5, 7. P contains all 6 invariants but not entire
    # cycles. Exact Fejer identity is for P U^m P, not (P U P)^m.
    U=list(range(6))
    P=set(range(6))
    j=6
    for d in (3,5,7):
        U.extend(j+(i+1)%d for i in range(d))
        P.update(j+i for i in range(d) if i%2==0)
        j+=d
    need(any(U[i] not in P for i in P),"toy cutoff does not commute with the unitary")
    layers=[]
    different=0
    for m in range(1,18):
        raw=compressed=0
        for i in P:
            x=i
            alive=True
            for _ in range(m):
                x=U[x]
                alive=alive and x in P
            if x==i:
                raw+=1
                compressed+=alive
        layers.append(raw)
        different+=int(raw!=compressed)
    need(different>0,"punctured cycle exhibits projection/power distinction")
    trials=[]
    for M in (2,4,6,9,12,17):
        direct=0
        for i in P:
            x=i
            C=Counter()
            for _ in range(M+1):
                C[x]+=1
                x=U[x]
            direct+=sum(a*a for a in C.values())
        trace_after_division=Q(direct,M+1)
        expanded=len(P)+2*sum(Q(M+1-m,M+1)*layers[m-1] for m in range(1,M+1))
        need(trace_after_division==expanded and expanded>=(M+1)*factorial(3),
             "exact positive Fejer trace and invariant six-dimensional lower bound")
        trials.append(dict(clock_limit=M,compressed_Fejer_trace=str(expanded),invariant_lower=(M+1)*6,
                           cutoff_rank=len(P)))
    return dict(equivariant_rank_controls=ranks,clock_powers_differing_from_compressed_powers=different,
                Fejer_toy_fixtures=trials)


def main():
    print(json.dumps(dict(
        exact_periodic_Dirichlet_cutoff=periodic_controls(),
        finite_native_tau_adaptive_thresholds=adaptive_arithmetic(),
        exact_polynomial_matrix_trace_toy=matrix_flat_controls(),
        equivariant_rank_and_Fejer_finite_checks=equivariant_and_fejer(),
        scope="Exact arithmetic finite controls only; no native long-clock distribution or semiclassical limit is inferred."
    ),indent=2,sort_keys=True))


if __name__=="__main__":
    main()
