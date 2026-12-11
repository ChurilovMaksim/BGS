#!/usr/bin/env python3
"""Exact finite controls for auxiliary microscopic RMT, not pinned native U."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import argparse
import hashlib
import json
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, factorial, isqrt
from pathlib import Path


def poly(L,seq):
    out=Counter()
    for i,c in seq:
        out[i%L]+=c
    return {i:c for i,c in out.items() if c}

def mul(L,a,b):
    return poly(L,((i+j,u*v) for i,u in a.items() for j,v in b.items()))

def conj(L,a):
    return poly(L,((-i,v) for i,v in a.items()))

def plus(L,*ps):
    return poly(L,((i,a) for p in ps for i,a in p.items()))

def scale(a,p):
    return {i:a*c for i,c in p.items() if a*c}

def div_monic(p,q):
    p=list(p)
    ans=[0]*max(0,len(p)-len(q)+1)
    for i in range(len(p)-1,len(q)-2,-1):
        a=p[i]
        ans[i-len(q)+1]=a
        for j,c in enumerate(q):
            p[i-len(q)+1+j]-=a*c
    return ans,p[:len(q)-1]

@lru_cache(maxsize=None)
def phi(n):
    p=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:
            p,r=div_monic(p,phi(d))
            assert not any(r)
    return p

def red(L,p):
    _,r=div_monic([p.get(i,0) for i in range(L)],phi(L))
    return {i:c for i,c in enumerate(r) if c}

def root_phase_controls():
    tests=aliases=balanced=0
    for q in (5,8,11,15,21,32,41):
        freqs=list(range(-2*q,2*q+1))
        for m in freqs:
            avg=red(q,poly(q,((j*m,Q(1,q)) for j in range(q))))
            assert avg==({0:1} if m%q==0 else {})
            if 0<abs(m)<q:
                assert not avg
            aliases+=m!=0 and m%q==0
            tests+=1
        for exps in ((0,0,0),(2,-2,0),(1,1,-2),(3,3,-2),(-2,-2,4)):
            parity=sum(exps)
            assert abs(parity)<q
            avg=red(q,poly(q,((j*parity,Q(1,q)) for j in range(q))))
            assert avg==({0:1} if parity==0 else {})
            balanced+=1
    return dict(exact_character_averages=tests,detected_discrete_root_aliases=aliases,
                exact_balanced_or_unbalanced_tuples=balanced,
                scope="A finite root average is used only below alias; continuous Haar keeps exactly total frequency zero.")

@lru_cache(maxsize=None)
def partitions(n):
    if n==0:
        return ((),)
    out=[]
    for p in partitions(n-1):
        out.append(p+((n-1,),))
        for j in range(len(p)):
            out.append(p[:j]+(p[j]+(n-1,),)+p[j+1:])
    return tuple(out)

def mu(p):
    v=1
    for block in p:
        v*=(-1)**(len(block)-1)*factorial(len(block)-1)
    return v

def refines(a,b):
    pos={x:i for i,S in enumerate(b) for x in S}
    return all(all(pos[j]==pos[S[0]] for j in S) for S in a)

def phase_partition_controls():
    mu_checks=0
    for k in range(1,7):
        ps=partitions(k)
        assert len(ps)==len(set(ps))
        for upper in ps:
            assert sum(mu(p) for p in ps if refines(p,upper))==int(len(upper)==k)
            mu_checks+=1
    cases=Counter()
    for L,lev in ((5,(0,0,1,3)),(7,(0,1,1,4,6)),(12,(0,1,3,3,5,8))):
        for exps in ((0,),(1,-1),(0,0),(3,-3,0),(2,2,-4),(1,1,1,-3),
                     (0,-1,-1,2),(4,4,-3,-5,0),(2,2,-1,-1,-1,-1),
                     (0,0,0,0,0,0),(7,7,-4,-1,0),(1,2,3,4,5,6)):
            k=len(exps)
            a=poly(L,((sum(m*lev[j] for m,j in zip(exps,inds)),1)
                        for inds in permutations(range(len(lev)),k)))
            terms=[]
            for p in partitions(k):
                w={0:1}
                ss=[sum(exps[j] for j in S) for S in p]
                if sum(exps)==0:
                    pos=sum(u for u in ss if u>0)
                    assert pos==sum(-u for u in ss if u<0)
                    assert pos <= sum(u for u in exps if u>0)
                for m in ss:
                    t=poly(L,((m*x,1) for x in lev))
                    if m==0:
                        assert t=={0:len(lev)}
                        cases["zero_block_exponents_handled"]+=1
                    w=mul(L,w,t)
                terms.append(scale(mu(p),w))
            assert a==plus(L,*terms)
            cases["exact_distinct_label_expansions"]+=1
            cases["balanced_expansions"]+=sum(exps)==0
            cases["repeated_exponent_expansions"]+=len(set(exps))<k
            cases["distinct_labels_can_share_same_phase"]+=len(set(lev))<len(lev)
    return dict(partition_poset_Mobius_checks=mu_checks,**cases)

@lru_cache(maxsize=None)
def signed_perm(k):
    return tuple((p,(-1)**sum(p[i]>p[j] for i in range(k) for j in range(i+1,k)))
                 for p in permutations(range(k)))

def det(L,M):
    terms=[]
    for p,s in signed_perm(len(M)):
        q={0:1}
        for i,j in enumerate(p):
            q=mul(L,q,M[i][j])
        terms.append(scale(s,q))
    return plus(L,*terms)

def dpp_case(L,r):
    # G is L times the rank-r discrete Fourier projection.
    G=[[poly(L,((k*(a-b),1) for k in range(r))) for b in range(L)] for a in range(L)]
    for a,b in product(range(L),repeat=2):
        G2=plus(L,*(mul(L,G[a][j],G[j][b]) for j in range(L)))
        assert red(L,G2)==red(L,scale(L,G[a][b]))
    pm={}; include={}
    for S in combinations(range(L),r):
        w=red(L,det(L,[[G[a][b] for b in S] for a in S]))
        vand={0:1}
        for a,b in combinations(S,2):
            vand=mul(L,vand,poly(L,((b,1),(a,-1))))
        assert w==red(L,mul(L,vand,conj(L,vand)))
        assert w  # distinct sites => nonzero complex Fourier Vandermonde
        pm[S]=w
        for k in range(r+1):
            for A in combinations(S,k):
                include[A]=plus(L,include.get(A,{}),w)
    assert red(L,include[()])=={0:L**r}
    for A,w in include.items():
        d=det(L,[[G[a][b] for b in A] for a in A])
        assert red(L,w)==red(L,scale(L**(r-len(A)),d))
    for A in combinations(range(L),r+1):
        assert red(L,det(L,[[G[a][b] for b in A] for a in A]))=={}
    h=tuple(Q(2*a%5,4) for a in range(L))
    # Weighted product/Laplace expansion exactly in the root-polynomial field.
    def pnum(a):
        v=Q(1)
        for j in a:
            v*=h[j]
        return v
    def prob0(a):
        v=Q(1)
        for j in a:
            v*=1-h[j]
        return v
    direct=red(L,plus(L,*(scale(prob0(S),w) for S,w in pm.items())))
    incl=red(L,plus(L,*(scale((-1)**len(A)*pnum(A),w) for A,w in include.items())))
    assert direct==incl
    return dict(grid_size=L,rank=r,projector_entry_checks=L*L,
                exact_positive_full_subsets=len(pm),exact_inclusion_moments=len(include),
                vanishing_rank_plus_one_minors=comb(L,r+1),
                exact_weighted_product_expansion=True)

def bonferroni():
    checks=endpoints=0
    for k in range(6):
        for h in product((Q(0),Q(1,4),Q(1,2),Q(1)),repeat=k):
            p=Q(1)
            ep=[Q(1)]+[Q(0)]*k
            for z in h:
                p*=1-z
                for j in range(k,0,-1):
                    ep[j]+=z*ep[j-1]
            for j in range(k+2):
                v=sum((-1)**a*ep[a] for a in range(min(j,k)+1))
                assert ((v>=p) if j%2==0 else (v<=p))
                assert j<k or v==p
                checks+=1
                endpoints+=j>=k
    for ell in range(1,101):
        for j in range(ell):
            assert sum((-1)**h*comb(ell,h) for h in range(j+1))==(-1)**j*comb(ell-1,j)
    return dict(deterministic_rational_Bonferroni_checks=checks,
                exact_complete_truncations=endpoints,integer_partial_binomial_checks=5050)

def clocks():
    # c is illustrative; the proof obtains a universal positive c, not this number.
    c=Q(1,10**12)
    rows=[]
    for B,k in ((1,1),(2,2),(8,4),(32,8)):
        M=int(4*B*B*(13+2*B+k)/c)+1
        N=M*M
        s=B*N
        beta=Q(1,N*N)
        eta=c*beta**2/(s*s*N**12)
        clock=N**20
        assert (clock-1)*eta>=c*N*N/(2*B*B)
        # log 7100 < 13, log N <= sqrt N, and N^(k) safely bounds a
        # fixed tuple exponent budget conditional on its cutoff constant.
        log_upper=(13+2*s+k)*M
        assert (clock-1)*eta>=2*log_upper
        rows.append(dict(B=B,fixed_fourier_tuple_exponent=k,illustrative_threshold_N=str(N)))
    growing=[]
    for k in (1,2,4,8):
        d=4*k*k*(13+3*k)/c
        # N=M^10, K=N^(11/10), hence N^(1/5)=M².
        M=isqrt(int(d))+2
        N=M**10
        K=M**11
        s=k*K
        beta=Q(1,N*N)
        eta=c*beta**2/(s*s*N**12)
        clock=N**20
        log_upper=(13+2*s+2*k)*M**5
        assert (clock-1)*eta>=c*M**18/(2*k*k)
        assert (clock-1)*eta>=2*log_upper
        assert s*beta<Q(1,10**12)
        growing.append(dict(fixed_k=k,illustrative_threshold_N=str(N),
                            cutoff_exponent="11/10",exponential_damping_exponent="9/5",
                            trace_log_exponent_with_logN_le_sqrtN="8/5"))
    return dict(illustrative_c=str(c),c_is_not_an_asserted_theorem_constant=True,
                clock_power=20,kick_power=-3,gap_input="c beta^2/(s^2 N^12)",
                trace_prefactor="7100 N^(2s-2)",fixed_B=rows,growing_cutoff=growing)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    res=dict(status="pass",scope="auxiliary microscopic interface controls; no toy is pinned U",
             verifier_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             origin_orthogonality=root_phase_controls(),
             distinct_labels=phase_partition_controls(),
             discrete_fourier_projection_DPP=[dpp_case(L,r) for L,r in ((5,2),(6,3),(8,3),(9,4),(12,4))],
             deterministic_Bonferroni=bonferroni(),polynomial_clock_arithmetic=clocks())
    data=json.dumps(res,sort_keys=True,indent=2)+"\n"
    if args.out:
        args.out.write_text(data,encoding="utf-8")
    print(data,end="")

if __name__=="__main__":
    main()
