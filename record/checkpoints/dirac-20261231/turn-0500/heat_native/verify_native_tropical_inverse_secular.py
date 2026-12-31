#!/usr/bin/env python3
"""Exact tropical support and relative Rouche guards with zero-coefficient adverse controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from math import comb


def elementary(n,k):
    c=[1]
    for j in range(n):
        r=-1 if j<k else 1
        c=[(c[h] if h<len(c) else 0)+(r*c[h-1] if h else 0) for h in range(len(c)+1)]
    return c


def discrete():
    num=0; ratio=0
    for n in range(1,63):
        xs=[Q(j,n) for j in range(n+1)]
        for v in (Q(j,19) for j in range(-43,44)):
            M=max(x*(1-x)+v*x for x in xs)
            Mcont=0 if v<=-1 else v if v>=1 else (1+v)**2/4
            assert 0<=Mcont-M<=Q(1,4*n*n);num+=1
        for ell in list(range(-n,0))+list(range(2,n+2)):
            assert 2*(1+abs(ell))<=3*ell*(ell-1) and ell*(ell-1)>=2;ratio+=1
    return num,ratio


def annuli():
    nroot=bad=0;ratios=[]
    for n in range(1,17):
        for k in range(n+1):
            c=elementary(n,k)
            if 0 in c: bad+=1; continue
            assert abs(c[-1])==abs(c[0])==1
            q=max(map(abs,c)); lv=(4*(n+1)*q)**4;V=lv**2;rho=Q(1,lv)
            rs=[]
            for j in range(1,n+1):
                ratiosum=Q(0);ai=Q(abs(c[j-1]),abs(c[j]));r=ai*Q(V)**(-(n-2*j+1));rs.append(r)
                for m in range(n+1):
                    l=m-j+1
                    if l in (0,1): continue
                    fac=Q(abs(c[m]),abs(c[j-1]))*ai**l*Q(V)**(-l*(l-1))
                    ratiosum+=fac*(1+(rho if l>=0 else -rho))**l
                assert ratiosum<rho; ratios.append(float(ratiosum/rho));nroot+=1
            assert all(y*(1-rho)>x*(1+rho) for x,y in zip(rs,rs[1:]))
            if n%2:
                m=n//2
                assert rs[m]==1 and all(r*(1+rho)<1 for r in rs[:m]) and all(r*(1-rho)>1 for r in rs[m+1:])
                prod=Q(1)
                for r in rs[m+1:]: prod*=r
                assert prod==abs(c[m])*V**(m*(m+1))
    # No universal radial filling without interior coefficients: a perfect clock keeps all moduli one.
    assert elementary(2,1)==[1,0,-1] and max(ratios)<.01
    return nroot,bad,max(ratios)


if __name__=='__main__':
    a,b=discrete();c,d,e=annuli()
    print(f'{a} exact Legendre grid envelopes, {b} signed-integer exponent gaps, {c} exact coefficient-ratio Rouche disks; {d} vanishing-character hostile controls; worst relative tail {e:.3e}.')
