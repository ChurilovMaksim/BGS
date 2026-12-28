"""Finite vector gauge anchor and dual calendar normalization checks only.
No approximation of an unpowered native trace by a random history is asserted.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from collections import Counter

def main():
    ncases=0
    for N in [3,5]:
        pts=list(product(range(N),repeat=2))
        z=(0,0)
        def add(a,b):return tuple((a[i]+b[i])%N for i in [0,1])
        def C(a):return ((3*a[0]+2*a[1])%N,(4*a[0]+3*a[1])%N)
        def CT(a):return ((3*a[0]+4*a[1])%N,(2*a[0]+3*a[1])%N)
        def dot(a,b):return sum(x*y for x,y in zip(a,b))%N
        d=3;anchors=[1,3];counts=Counter()
        for b in product(pts,repeat=d):
            a=z;ret=[]
            for j,m in enumerate(b,1):
                a=add(C(a),m)
                if j in anchors:ret.append(a)
            counts[tuple(ret)]+=1
        assert len(counts)==N**(2*len(anchors)) and set(counts.values())=={N**(2*(d-len(anchors)))}
        # Compute induced dual calendars backwards: anchor at time t contributes
        # CT^(t-1-j) ξ_t to mark index j<t. Surjectivity makes zero word iff zero dual.
        for xi in product(pts,repeat=len(anchors)):
            calendar=[]
            for j in range(d):
                s=z
                for t,x in zip(anchors,xi):
                    if j<t:
                        y=x
                        for _ in range(t-j-1):y=CT(y)
                        s=add(s,y)
                calendar.append(s)
            assert all(x==z for x in calendar)==all(x==z for x in xi)
            # Exact phase identity on deterministic sample marks.
            b=[(1,2),(2,0),(0,1)];a=z;ret=[]
            for j,m in enumerate(b,1):
                a=add(C(a),m)
                if j in anchors:ret.append(a)
            assert sum(dot(x,y) for x,y in zip(xi,ret))%N==sum(dot(x,y) for x,y in zip(calendar,b))%N
            ncases+=1
    print('PASS all full-vector anchor fibres and exact induced zero-dual/calendar pairing',ncases)
if __name__=='__main__':main()
