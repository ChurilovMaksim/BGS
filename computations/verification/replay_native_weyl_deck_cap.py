#!/usr/bin/env python3
"""Exact finite Dirichlet, signed cap-projection and bare deck controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import argparse
import hashlib
import json
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache, total_ordering
from itertools import product
from math import isqrt
from pathlib import Path


@total_ordering
@dataclass(frozen=True)
class Root2:
    a: F = F(0)
    b: F = F(0)

    @staticmethod
    def cast(x):
        return x if isinstance(x,Root2) else Root2(F(x))

    def __add__(x,y):
        y=x.cast(y)
        return Root2(x.a+y.a,x.b+y.b)

    __radd__=__add__

    def __neg__(x):
        return Root2(-x.a,-x.b)

    def __sub__(x,y):
        return x+-x.cast(y)

    def __rsub__(x,y):
        return x.cast(y)+-x

    def __mul__(x,y):
        y=x.cast(y)
        return Root2(x.a*y.a+2*x.b*y.b,x.a*y.b+x.b*y.a)

    __rmul__=__mul__

    def __truediv__(x,y):
        y=x.cast(y)
        z=y.a*y.a-2*y.b*y.b
        assert z
        return x*Root2(y.a/z,-y.b/z)

    def __pow__(x,n):
        if n<0:
            return (x.cast(1)/x)**(-n)
        if not n:
            return x.cast(1)
        v=x**(n//2)
        return v*v*(x if n%2 else 1)

    def __eq__(x,y):
        if not isinstance(y,(Root2,int,F)):
            return NotImplemented
        y=x.cast(y)
        return x.a==y.a and x.b==y.b

    def sign(x):
        a,b=x.a,x.b
        if not a:
            return (b>0)-(b<0)
        if not b or (a>0)==(b>0):
            return (a>0)-(a<0)
        q=a*a-2*b*b
        assert q  # nonzero rational square cannot equal twice another nonzero rational square
        return ((a>0)-(a<0))*((q>0)-(q<0))

    def __lt__(x,y):
        return (x-x.cast(y)).sign()<0

    def __abs__(x):
        return -x if x.sign()<0 else x

Z=Root2()
ONE=Root2(F(1))
SQ=Root2(F(0),F(1))
LAM=3+2*SQ
LAMI=3-2*SQ
T=(3,2,4,3)
I=(1,0,0,1)

def add(a,b):
    return a[0]+b[0],a[1]+b[1]

def sub(a,b):
    return a[0]-b[0],a[1]-b[1]

def mul(k,a):
    return k*a[0],k*a[1]

def mv(t,a):
    return t[0]*a[0]+t[1]*a[1],t[2]*a[0]+t[3]*a[1]

def mm(t,s):
    a,b,c,d=t
    e,f,g,h=s
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h

@lru_cache(maxsize=None)
def power(m):
    if not m:
        return I
    p=power(m//2)
    q=mm(p,p)
    return mm(T,q) if m%2 else q

def minus_i(t):
    return t[0]-1,t[1],t[2],t[3]-1

def det(t):
    return t[0]*t[3]-t[1]*t[2]

def solve(t,w):
    a,b,c,d=t
    n=det(t)
    assert n
    x,y=d*w[0]-b*w[1],a*w[1]-c*w[0]
    return None if x%n or y%n else (x//n,y//n)

def uc(a):
    return a[0]+a[1]*SQ/2

def sc(a):
    return a[0]-a[1]*SQ/2

@lru_cache(maxsize=None)
def rad(a):
    return abs(a[0])+abs(a[1])*SQ/2

@lru_cache(maxsize=None)
def edge(m):
    return 1-LAMI**m

@lru_cache(maxsize=None)
def pows(m):
    return LAMI**m

def lift(x,js):
    states=[x]
    for b in js:
        states.append(add(mv(T,states[-1]),b))
    return states

def dirichlet(states,js,J):
    m=len(js)
    d=sub(states[-1],states[0])
    D=minus_i(power(m))
    term=lift((0,0),js)[-1]
    assert solve(D,sub(d,term))==states[0]
    assert det(D)==2-power(m)[0]-power(m)[3]<0
    M=(9+SQ/2)*J
    assert all(rad(b)<=M for b in js)
    # Independent endpoint reconstruction using scalar geometric sums.
    ub=(uc(d)-sum((pows(i+1)*uc(b) for i,b in enumerate(js)),Z))/edge(m)
    sb=(sum((pows(m-1-i)*sc(b) for i,b in enumerate(js)),Z)-sc(d))/edge(m)
    assert ub==uc(states[m]) and sb==sc(states[0])
    X=13*J
    for j,a in enumerate(states):
        uu=pows(m-j)*ub-sum((pows(i+1-j)*uc(js[i]) for i in range(j,m)),Z)
        ss=pows(j)*sb+sum((pows(j-1-i)*sc(js[i]) for i in range(j)),Z)
        assert uu==uc(a) and ss==sc(a)
        assert max(abs(uu),abs(ss))==rad(a)
        assert abs(uu)<=pows(m-j)*abs(uc(d))/edge(m)+M/(LAM-1)
        assert abs(ss)<=pows(j)*abs(sc(d))/edge(m)+M/(1-LAMI)
        assert rad(a)<=X+2*rad(d)*max(pows(j),pows(m-j))
    return d

def finite_dirichlet():
    count=Counter()
    for j in (0,1,2):
        jumps=((0,0),) if not j else ((0,0),(9*j,j),(-9*j,-j),(9*j,-j),(-9*j,j),(0,j),(0,-j))
        for m in (1,2,3):
            for js in product(jumps,repeat=m):
                for x in product(range(-1,2),repeat=2):
                    states=lift(x,js)
                    d=dirichlet(states,js,j)
                    count["exact_dirichlet_paths"]+=1
                    count["all_clock_radii"]+=m+1
                    if m>=2:
                        for q in range(1,m//2+1):
                            H=13*j+2*rad(d)*pows(q)
                            assert rad(states[q])<=H and rad(states[m-q])<=H
                            count["both_endcuts"]+=1
                    for N in (3,5,9):
                        if any(v%N for v in d):
                            continue
                        w=tuple(v//N for v in d)
                        n=(2,-3)
                        x2=add(x,mul(N,n))
                        states2=lift(x2,js)
                        w2=tuple(v//N for v in sub(states2[-1],x2))
                        D=minus_i(power(m))
                        assert w2==add(w,mv(D,n))
                        assert solve(D,sub(w,w2))==mul(-1,n)
                        assert solve(D,sub(mul(N,w),lift((0,0),js)[-1]))==x
                        assert solve(D,sub(mul(N,w2),lift((0,0),js)[-1]))==x2
                        count["unique_specified_rep_lifts"]+=1
    assert count["unique_specified_rep_lifts"]>0
    return dict(count)

# Toy signed letters. Distinct signed letters with jump zero genuinely cancel
# in the matrix construction, but are retained in independent word enumeration.
TOY=(((0,0),2),((0,0),-1),((0,1),2),((0,-1),-2),
     ((2,4),-1),((-2,-4),1),((1,0),1),((-1,0),-1))
TOY_MAX=max(rad(b) for b,_ in TOY)

def apply(toy,vec,cap):
    out=Counter()
    for x,a in vec.items():
        for y,b in toy[x].items():
            if cap is None or rad(y)<=cap:
                out[y]+=a*b
    return {y:a for y,a in out.items() if a}

def toy_case(N,M,steps,q,sourceM=None):
    if sourceM is None:
        sourceM=M
    def in_grid(a):
        return max(abs(v) for v in a)<=M
    class Toy:
        @lru_cache(maxsize=None)
        def __getitem__(self,x):
            cols=Counter()
            for b,c in TOY:
                y=add(mv(T,x),b)
                if in_grid(y):
                    cols[y]+=c
            return dict(cols)
    toy=Toy()
    stats=Counter()
    for x in product(range(-sourceM,sourceM+1),repeat=2):
        by_return=defaultdict(list)
        # Exact direct word traversal, no matrix products or aggregation.
        def visit(j,a,w,left=None,right=None):
            if j==steps:
                stats["surviving_toy_indexed_words"]+=1
                d=sub(a,x)
                if d[0]%N==d[1]%N==0:
                    by_return[a].append((w,left,right))
                return
            ax=mv(T,a)
            for b,c in TOY:
                y=add(ax,b)
                if in_grid(y):
                    visit(j+1,y,w*c,y if j+1==q else left,y if j+1==steps-q else right)
        visit(0,x,1)
        vec={x:1}
        prefix={}
        for j in range(1,steps+1):
            vec=apply(toy,vec,None)
            if j==q:
                prefix=vec
        assert {y:z for y,z in vec.items() if all(v%N==0 for v in sub(y,x))} == {
            y:z for y,words in by_return.items() if (z:=sum(w for w,_,_ in words))}
        for y,words in by_return.items():
            d=sub(y,x)
            # Tight scalar bound instead of the coarser native constant 13.
            cap=TOY_MAX/(1-LAMI)+rad(d)*pows(q)/edge(steps)
            assert all(rad(l)<=cap and rad(r)<=cap for _,l,r in words)
            capped={x:1}
            for j in range(1,steps+1):
                capped=apply(toy,capped,cap if j in (q,steps-q) else None)
                if j==q:
                    stats["first_cap_changes_unconditioned_prefix"]+=capped!=prefix
            assert capped.get(y,0)==vec.get(y,0)==sum(w for w,_,_ in words)
            stats["capped_return_pairs"]+=1
            stats["all_return_words_retained"]+=len(words)
            stats["nonzero_winding_return_pairs"]+=d!=(0,0)
            stats["capped_operator_changes_unconditioned_columns"]+=capped!=vec
    assert stats["all_return_words_retained"]>0
    assert stats["nonzero_winding_return_pairs"]>0
    return dict(N=N,half_window=M,source_half_window=sourceM,steps=steps,endcut=q,counts=dict(stats))

def prime_bounds():
    rows=[]
    for p in (p for p in range(3,152,2) if all(p%d for d in range(2,1+isqrt(p)))):
        chi=1 if pow(2,(p-1)//2,p)==1 else -1
        assert pow(2,(p-1)//2,p)==chi%p
        m=p-chi
        tm=power(m)
        assert tuple(a%p for a in tm)==I
        D=minus_i(tm)
        alpha=(0,1)
        w=tuple(v//p for v in mv(D,alpha))
        assert mul(p,w)==mv(D,alpha)
        # Integer normalization of the field norm: Q(k,c)=2k^2-c^2.
        assert (2*w[0]**2-w[1]**2)*p*p==(2-tm[0]-tm[3])*(-1)
        assert solve(D,mul(p,w))==alpha
        assert solve(D,w) is None
        a,b=Tm_trace_pair(m)
        assert a==tm[0]+tm[3] and b==0
        rows.append(dict(prime=p,legendre_2=chi,clock=m,w=list(w),
                         norm=2*w[0]**2-w[1]**2))
    return rows

def Tm_trace_pair(m):
    s=LAM**m+LAMI**m
    assert s.a.denominator==s.b.denominator==1
    return int(s.a),int(s.b)

def representative_spacing():
    checks=0
    for m in range(1,17):
        D=minus_i(power(m))
        trace=power(m)[0]+power(m)[3]
        separation_squared=Root2(F(trace-2,2))
        for n in product(range(-4,5),repeat=2):
            if n==(0,0):
                continue
            q=uc(n)*sc(n)
            v=mv(D,n)
            assert abs(q)>=F(1,2)
            assert uc(v)*sc(v)==(2-trace)*q
            assert rad(v)**2>=abs(uc(v)*sc(v))>=separation_squared
            checks+=1
    return checks

def optimized_gamma():
    L=1+SQ
    U,V=uc((2,1)),sc((2,1))
    # For all integers n, the candidate forward difference has the sign of
    # V*L^(n+1)-U*L^(-n-1). The two checks below place its sign change at n=0.
    assert V<U<L**2*V
    def candidate(n):
        return (U*L**(-n)+V*L**(n+1))/(SQ*(1+L))
    assert candidate(0)==L/2
    checks=0
    for n in range(-32,33):
        a,b=candidate(n),candidate(n+1)
        assert a>=candidate(0)
        assert (b>a)==(n>=0) and b!=a
        checks+=1
    return dict(w=[2,1],minimizing_integer=0,rational_part="1/2",
                sqrt2_coefficient="1/2",neighbor_difference_checks=checks)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    toys=[toy_case(N,M,m,q,s) for N,M,m,q,s in ((3,8,4,1,None),(3,8,5,2,None),
                                                (5,9,6,2,None),(3,512,4,1,1))]
    assert any(toy["counts"].get("first_cap_changes_unconditioned_prefix",0) for toy in toys)
    assert any(toy["counts"].get("capped_operator_changes_unconditioned_columns",0) for toy in toys)
    rec=dict(status="pass",scope="exact finite controls; no asymptotic trace assertion",
             verifier_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             dirichlet=finite_dirichlet(),
             signed_toys=toys,
             bare_prime_obstructions=prime_bounds(),
             nonzero_deck_row_spacing_checks=representative_spacing(),
             optimized_gamma=optimized_gamma())
    data=json.dumps(rec,sort_keys=True,indent=2)+"\n"
    if args.out:
        args.out.write_text(data,encoding="utf-8")
    print(data,end="")

if __name__=="__main__":
    main()
