#!/usr/bin/env python3
"""Exact finite Fourier-order, twisted alias, and positive-box fixtures."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import argparse
import hashlib
import json
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd
from pathlib import Path


R=(3,4,2,3)
I=(1,0,0,1)

def add(a,b):
    return a[0]+b[0],a[1]+b[1]

def sub(a,b):
    return a[0]-b[0],a[1]-b[1]

def mul(k,a):
    return k*a[0],k*a[1]

def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]

def apply(M,a):
    return M[0]*a[0]+M[1]*a[1],M[2]*a[0]+M[3]*a[1]

def trans(M):
    return M[0],M[2],M[1],M[3]

def mm(A,B):
    a,b,c,d=A
    p,q,r,s=B
    return a*p+b*r,a*q+b*s,c*p+d*r,c*q+d*s

def power(n):
    v=I
    for _ in range(n):
        v=mm(R,v)
    return v

def minusi(A):
    return A[0]-1,A[1],A[2],A[3]-1

def detadj(A):
    a,b,c,d=A
    D=a*d-b*c
    B=d,-b,-c,a
    assert D and mm(A,B)==(D,0,0,D)
    return D,B

def exact_solve(A,b):
    D,B=detadj(A)
    v=apply(B,b)
    return None if any(x%D for x in v) else tuple(x//D for x in v)

@lru_cache(maxsize=None)
def labs(N):
    return tuple(product(range(N),repeat=2))

def subgroup_average(order,vals):
    """Average of e(v/order): exact root-of-unity sum by residue histogram."""
    h=Counter(v%order for v in vals)
    step=order
    for v in h:
        step=gcd(step,v)
    assert set(h)==set(range(0,order,step)) and len(set(h.values()))==1
    return int(step==order)

@lru_cache(maxsize=None)
def deck_char(N,d):
    return subgroup_average(N,(dot(d,a) for a in labs(N)))

def cover_ker(A):
    D,B=detadj(A)
    n=abs(D)
    sig=1 if D>0 else -1
    H=set()
    for b in labs(n):
        H.add(tuple(x%n for x in apply(B,mul(sig,b))))
        if len(H)==n:
            break
    assert len(H)==n
    assert all(not any(x%n for x in apply(A,a)) for a in H)
    return n,tuple(sorted(H))

def residue(v,N):
    return tuple(x%N for x in v)

def note_table(N,A,ells):
    """Synthetic finite diagonal cocycle with correct equivariance; not native U."""
    B=trans(A)
    tables={}
    for v in labs(N):
        tab=Counter()
        init=mul(-1,apply(B,v))
        for j,c in enumerate(((0,0),(1,0),(1,1),(-1,0),(4,-3),(-7,1))):
            tab[add(init,mul(N,c))]+=(-1)**j*(j+1)
        for j,l in enumerate(ells):
            for i,a in enumerate((v,add(v,(N,0)),add(v,(0,-N)))):
                freq=mul(-1,add(apply(B,a),mul(N,l)))
                tab[freq]+=(-1)**(j+i)*(2*j+i+1)
        tables[v]={a:b for a,b in tab.items() if b}
        assert all(residue(add(a,apply(B,v)),N)==(0,0) for a in tables[v])
    return tables

def direct_partial(N,A,tables,p,l,left):
    B=trans(A)
    u=mul(N,l)
    if not left:
        u=add(u,apply(B,u))
    return sum(w*tables[residue(k,N)].get(mul(-1,add(apply(B,k),u)),0) for k,w in p.items())

def gauge_partial(N,A,tables,p,l,left):
    B=trans(A)
    u=mul(N,l)
    if not left:
        u=add(u,apply(B,u))
    ans=0
    for k,w in p.items():
        b=mul(-1,add(apply(B,k),u))
        for v,tab in tables.items():
            if b in tab:
                char=deck_char(N,sub(v,k))
                ans+=w*tab[b]*char
    return ans

def alias_controls(N,m):
    A=minusi(power(m))
    AT=trans(A)
    n,ker=cover_ker(A)
    ells=((0,0),(1,0),(0,1),(2,-1),(-3,2))
    tables=note_table(N,A,ells)
    cutoff={(j,k):((3*j+5*k)%9)-4 for j,k in product(range(-N,N+1),repeat=2)}
    cutoff={k:v for k,v in cutoff.items() if v}
    counts=Counter()
    for ell in ells:
        v=mul(N,ell)
        lf=direct_partial(N,A,tables,cutoff,ell,True)
        rt=direct_partial(N,A,tables,cutoff,ell,False)
        assert gauge_partial(N,A,tables,cutoff,ell,True)==lf
        assert gauge_partial(N,A,tables,cutoff,ell,False)==rt
        assert direct_partial(N,A,tables,{add(k,v):a for k,a in cutoff.items()},ell,True)==rt
        counts["partial_trace_reindex_identities"]+=1
        counts["different_finite_cutoff_orders"]+=lf!=rt
        # Flat trace: evaluate the full root average on all twisted sectors.
        # First Ax=a/N is averaged over xi in ker A; then average the deck.
        support={}
        total=0
        for w,tab in tables.items():
            for b,c in tab.items():
                z=add(b,v)
                char=subgroup_average(n,(dot(z,xi) for xi in ker))
                x=exact_solve(AT,z)
                assert char==(x is not None)
                counts["ker_A_alias_tests"]+=1
                if x is None:
                    continue
                total+=c*deck_char(N,add(w,x))
                k=mul(-1,x)
                if residue(k,N)==w:
                    assert k not in support
                    support[k]=c
        assert total==sum(support.values())
        whole={k:1 for k in support}
        assert direct_partial(N,A,tables,whole,ell,True)==total
        shifted={sub(k,v):1 for k in support}
        assert direct_partial(N,A,tables,shifted,ell,False)==total
        counts["flat_weighted_twisted_averages"]+=1
        counts["finite_exact_supported_diagonal_indices"]+=len(support)
    # Alias-free modest test supports, followed by larger supports that do alias.
    aliases=[]
    for B in (1,3,8):
        pts=list(product(range(-B,B+1),repeat=2))
        got=[]
        for w in pts:
            char=subgroup_average(n,(dot(w,a) for a in ker))
            assert char==(exact_solve(AT,w) is not None)
            if char:
                got.append(w)
        aliases.append(dict(bandwidth=B,alias_count=len(got),nonzero_alias_count=len(got)-1))
    # Explicit noncommutation at the smallest cutoff: C_{0,0}=e(-N x_1).
    tab={(0,0):{(-N,0):1}}
    small={(0,0):1}
    v=(1,0)
    assert direct_partial(N,A,tab,small,v,True)==1
    assert direct_partial(N,A,tab,small,v,False)==0
    return dict(N=N,clock=m,determinant=n,gcd=gcd(N,n),gauge_alias_counts=aliases,
                exact_noncommutation_counterexample=True,**counts)

def expand_set(L,A,d):
    return {((a+j)%L) for a in A for j in range(-d,d+1)}

def shrink_set(L,A,d):
    return {a for a in A if all((a+j)%L in A for j in range(-d,d+1))}

def piece(L,start,length):
    return {(start+j)%L for j in range(length)}

def kernels():
    # A sampled powered Fejer kernel with rational cosines on Z/6.
    cs=[Q(1),Q(1,2),Q(-1,2),Q(-1),Q(-1,2),Q(1,2)]
    for s in (1,3,6):
        w=[(1+c)**s for c in cs]
        yield 6,1,[a/sum(w) for a in w],f"sampled_powered_Fejer_{s}"
    for L,d in ((11,1),(17,2),(23,3)):
        raw=[Q(1,2**(min(j,L-j)**2)) for j in range(L)]
        yield L,d,[a/sum(raw) for a in raw],"positive_rational_fixture"

def conv(L,box,G,x,y):
    return sum(G[(a-x)%L][(b-y)%L] for a,b in box)

def box_case(L,d,w,kernel_name):
    assert sum(w)==1 and min(w)>=0 and w==[w[-i%L] for i in range(L)]
    G=[[x*y for y in w] for x in w]
    eps=sum(G[i][j] for i,j in labs(L) if max(min(i,L-i),min(j,L-j))>d)
    e1=sum(w[i] for i in range(L) if min(i,L-i)>d)
    assert eps==1-(1-e1)**2 and 0<=eps<1
    specs=((L-1,4,1,3),(L-2,1,L-3,1),(0,L,L-2,3),
           (L-1,3,0,L),(0,0,1,2),(0,L,0,L),(2,L-1,1,L-2))
    points=labs(L)
    # Generic nonnegative (not necessarily probability) measure on the fixture.
    mass={v:Q((3*v[0]+5*v[1]+4)%17,7*L*L) for v in points}
    total=sum(mass.values())
    checks=zero_inner=full_side=0
    for a,n,b,m in specs:
        A=piece(L,a,n)
        B=piece(L,b,m)
        box=set(product(A,B))
        inner=set(product(shrink_set(L,A,d),shrink_set(L,B,d)))
        outer=set(product(expand_set(L,A,d),expand_set(L,B,d)))
        lo=hi=Q(0)
        sum_inner=sum_outer=Q(0)
        for x,y in points:
            g=Q((x,y) in box)
            pl=conv(L,inner,G,x,y)
            pu=conv(L,outer,G,x,y)
            assert 0<=pl<=1 and 0<=pu<=1
            assert pl-eps<=g<=pu/(1-eps)
            # The trimmed convolution is also the commonly used
            # 0<=h<=1 and h<=1_J+epsilon lower localizing test.
            assert pl<=g+eps
            lo+=mass[x,y]*pl
            hi+=mass[x,y]*pu
            sum_inner+=pl
            sum_outer+=pu
            checks+=1
        truth=sum(mass[v] for v in box)
        assert lo-eps*total<=truth<=hi/(1-eps)
        assert sum_inner==len(inner) and sum_outer==len(outer) # exact Haar normalizations
        zero_inner+=not inner
        full_side+=n==L or m==L
    return dict(grid=L,margin=d,kernel=kernel_name,product_tail=str(eps),
                pointwise_sandwich_checks=checks,positive_measure_sandwich_checks=len(specs),
                normalized_convolutions=2*len(specs),empty_trimmed_boxes=zero_inner,full_side_boxes=full_side)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    res=dict(status="pass",scope="synthetic exact Fourier and positive-box fixtures, not a native conditional-law simulation",
             verifier_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             finite_cover_fixtures=[alias_controls(N,m) for N,m in ((3,1),(7,3),(9,2))],
             positive_box_fixtures=[box_case(*z) for z in kernels()])
    data=json.dumps(res,sort_keys=True,indent=2)+"\n"
    if args.out:
        args.out.write_text(data,encoding="utf-8")
    print(data,end="")

if __name__=="__main__":
    main()
