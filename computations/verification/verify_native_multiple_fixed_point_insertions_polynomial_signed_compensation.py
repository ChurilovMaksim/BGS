if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite symbolic geometry and combinatorial scale controls; not native orbit simulation."""
import json
from pathlib import Path
from itertools import product, combinations
from fractions import Fraction


def rot(w,i):
    return w[i:]+w[:i]


def canon(w):
    return min(rot(w,i) for i in range(len(w)))


def primitive(w):
    return not any(len(w)%d==0 and w==w[:d]*(len(w)//d) for d in range(1,len(w)))


def zeros_runs(w):
    n=len(w)
    out=[]
    for i in range(n):
        if w[i]!=0 or w[(i-1)%n]==0:
            continue
        length=0
        while w[(i+length)%n]==0:
            length+=1
        out.append((i,length))
    return out


def reconstruct(w,r):
    n=len(w)
    starts=[i for i,l in zeros_runs(w) if l>=r]
    assert all(l==r+1 for _,l in zeros_runs(w) if l>=r)
    rem={((i+j)%n) for i in starts for j in range(r)}
    sites={((i+r)%n) for i in starts}
    kept=[i for i in range(n) if i not in rem]
    src=tuple(w[i] for i in kept)
    labels=tuple(j for j,i in enumerate(kept) if i in sites)
    j=next(j for j in range(len(src)) if rot(src,j)==canon(src))
    return rot(src,j),tuple(sorted((i-j)%len(src) for i in labels))


def main():
    checks=0
    nonprimitive_rejections=0
    for d in range(4,10):
        for r in (2,3):
            seen={}
            for src in product(range(3),repeat=d):
                if src[0]!=min(src) or canon(src)!=src or not primitive(src):
                    continue
                if any(l>=r for _,l in zeros_runs(src)):
                    continue
                sites=[i for i,x in enumerate(src) if x==0 and src[(i-1)%d]!=0 and src[(i+1)%d]!=0]
                for k in range(1,min(3,len(sites))+1):
                    for choice in combinations(sites,k):
                        w=tuple(y for i,x in enumerate(src) for y in (((0,)*r if i in choice else ())+(x,)))
                        assert primitive(w)
                        target=canon(w)
                        record=(src,choice)
                        assert target not in seen or seen[target]==record
                        assert reconstruct(target,r)==record
                        seen[target]=record
                        checks+=1
    # General finite bin collision inequality, including empty bins.
    bins=0
    for ns in product(range(5),repeat=8):
        M=sum(ns)
        ordered=sum(n*(n-1) for n in ns)
        assert Fraction(ordered) >= Fraction(M*M,8)-M
        bins+=1
    scale=[]
    for N in (41**2,41**3,41**4):
        for k in (1,2,3,4):
            r=0
            L=1
            while L<N:
                L*=6
                r+=1
            r+=4
            L*=6**4
            d=(3*N)//2-k*r
            assert d>N
            # Exact normalized leading N^k scaling of N*d^(2k-1)/L^k.
            val=Fraction(N*d**(2*k-1),L**k*N**k)
            assert val>0
            scale.append({'N':N,'k':k,'positive_normalized_model_scale':float(val)})
    out={'symbolic_primitive_injective_roundtrips':checks,'exact_bin_inequalities':bins,'scale_fixtures':scale,'scope':'finite symbolic run deletion and combinatorial/integer controls only'}
    print(json.dumps({k:v for k,v in out.items() if k!='scale_fixtures'},indent=2))


if __name__=='__main__':
    main()
