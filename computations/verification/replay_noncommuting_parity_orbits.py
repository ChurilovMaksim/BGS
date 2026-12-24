#!/usr/bin/env python3
"""Exact signed-orbit controls for the noncommuting odd-sine parity obstruction."""
from math import gcd


def require(c,label):
    if not c:
        raise RuntimeError(label)


def Q(z):
    b,a=z
    return 4*(b*b+4*a*b-a*a)


def omega(z,w):
    b,a=z;c,d=w
    return a*c-b*d


def main():
    require(Q((1,0))==4 and Q((18,-4))==80 and Q((-16,4))==-64
            and omega((18,-4),(-16,4))==-8,'integer conic and polarization')
    for q in (7,49,343,2401):
        T=8*q//7;v=(1,0);points=[]
        for _ in range(T):
            points.append(v)
            b,a=v
            v=((17*b-4*a)%q,(-4*b+a)%q)
        require(v==(1,0) and len(set(points))==T,'exact orbit')
        L=T//2
        require(all(points[j+L]==tuple(-x%q for x in points[j]) for j in range(L)),
                'odd half-period cancellation')
        # Dictionary implements exact conic sum comparison without O(T^2) search.
        lookup={v:(j,1) for j,v in enumerate(points[:L])}
        lookup.update({tuple(-x%q for x in v):(j,-1) for j,v in enumerate(points[:L])})
        w=(18%q,-4%q); matches=[]
        for u,(i,s) in lookup.items():
            v=tuple((a-b)%q for a,b in zip(w,u))
            if v in lookup:
                j,t=lookup[v]
                if i<j:matches.append((i,j,s,t,omega(u,v)%q))
        require(matches==[(0,1,1,1,4%q)],'unique ordered commutator contribution')
        require(gcd(80*64*8,q)==1,'conic unit checks')
        print(f'q={q}; T={T}; single signed pair {matches[0]}')
    print('PASS: unique nonzero commutator coefficient on four full odd-prime orbit towers')


if __name__=='__main__':
    main()
