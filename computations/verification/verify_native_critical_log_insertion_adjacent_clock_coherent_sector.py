if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite critical-scale, rectangle and symbolic injection controls; not native orbit simulation."""
import json
from pathlib import Path
from itertools import product
from fractions import Fraction


def primitive(word):
    n=len(word)
    return not any(n%d==0 and word==word[:d]*(n//d) for d in range(1,n))


def cyclic_run(word,r):
    n=len(word)
    return any(all(word[(i+j)%n]==0 for j in range(r)) for i in range(n))


def canon(word):
    return min(word[i:]+word[:i] for i in range(len(word)))


def integral(u,s,L,a,b,c):
    # q(v,t)=1+a*v+b*t+c*v*t, integrated over [u/L,u] x [0,s].
    lo=u/L
    return (u-lo)*(s+b*s*s/2)+(u*u-lo*lo)/2*(a*s+c*s*s/2)


def main():
    count=0
    for d in range(3,9):
        for r in (2,3,4):
            targets=[{},{}]
            for x in product(range(3),repeat=d):
                # Discrete last-exit aperture: first is p, next is non-p.
                if x[0]!=0 or x[1]==0 or not primitive(x) or cyclic_run(x,r):
                    continue
                for a,l in enumerate((r,r+1)):
                    y=x+(0,)*l
                    assert primitive(y)
                    key=canon(y)
                    assert key not in targets[a] or targets[a][key]==x
                    targets[a][key]=x
                    count+=1
    rchecks=0
    for N in (41,41**2,41**3,41**4):
        for lam in (5,6,7):
            p=1
            r0=0
            while p<N:
                p*=lam
                r0+=1
            for b0 in (0,3,8):
                r=r0+b0
                L=lam**r
                assert Fraction(1,lam**(b0+1)) <= Fraction(N,L) <= Fraction(1,lam**b0)
                for u,s in ((Fraction(1,20),Fraction(1,100)),(-Fraction(1,20),Fraction(1,100)),(Fraction(1,20),-Fraction(1,100)),(-Fraction(1,20),-Fraction(1,100))):
                    for a,b,c in ((0,0,0),(1,-1,1),(-1,1,-1)):
                        dr=integral(u,s,L,a,b,c)
                        dr1=integral(u,s,L*lam,a,b,c)
                        assert abs(dr1-dr)<=2*abs(u*s)/L
                        rchecks+=1
    norm=[]
    for N in (41,1681,68921):
        # Exact integer numerator of tent on integer clocks.
        low=(5*N+3)//4
        high=7*N//4
        num=0
        for m in range(low,high):
            wn=max(0,N-2*abs(2*m-3*N))
            num+=16*wn*wn*m*(m+1)
        val=Fraction(num,N**5)
        assert 1<val<10
        norm.append({'N':N,'normalized_clock_weight':float(val)})
    out={'symbolic_injection_checks':count,'exact_rectangle_scale_checks':rchecks,'weighted_clock_normalization':norm,'scope':'finite symbolic/rectangle/integer controls, not physical geometry proof'}
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
