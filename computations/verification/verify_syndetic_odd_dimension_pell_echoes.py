#!/usr/bin/env python3
"""Finite rational and parity controls for the native physical Pell echo.
Not a proof of stationary phase, action refocusing, or the all-odd BGS law.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from itertools import product

def pell(n):
    p,q=1,0
    for j in range(1,n+1):
        p,q=p+2*q,p+q
        assert p*p-2*q*q == (-1)**j
        assert p%2==1 and q%2==j%2
    return p,q

def tr(k):
    return {0:4,1:2,7:-2,6:-1,8:-1}.get(abs(k),0)

def raw(k,l):
    if l==0:
        return 2000*(abs(k)==7)+100*tr(k)-400*(k==0),5*(tr(k+1)-tr(k-1))
    return -3*tr(k),-4*l*tr(k)

def run():
    Q,_=pell(207); tau=F(1,10**80); eta=Q*tau
    beta=F(1650797,4000000)
    modes={}
    for k,l in product(range(-9,10),range(-1,2)):
        a,b=raw(k,l)
        if a or b:
            modes[k,l]=((-1)**((k*l)%2)*a,(-1)**((k*l)%2)*b)
    assert len(modes)==32
    assert all(modes[-k,-l]==(a,-b) for (k,l),(a,b) in modes.items())
    phase_checks=0
    for m in range(1,210,2):
        h,v=pell(m)
        for a,b in product(range(-5,6), repeat=2):
            n1,n2=h*a-2*v*b,-v*a+h*b
            for sign in (-1,1):
                exp=(2*n1*n2+sign*v*(a*a-2*b*b))%4
                expected={(0,0):0,(0,1):2,(1,0):(-sign*v)%4,(1,1):(-sign*v)%4}[a%2,b%2]
                assert exp==expected
                phase_checks+=1
    cov=0
    for m in (9,23,69,207):
        h,v=pell(m); assert Q%h==0 and (Q//h)%2==1
        assert h>9 and all(k%h or l%h for k,l in modes)
        M=2*h
        base={(k%M,l%M):c for (k,l),c in modes.items()}
        evolved=base
        for lag in range(m):
            d=set(evolved)&set(base)
            z=sum(evolved[u][0]*base[u][0]+evolved[u][1]*base[u][1] for u in d)
            assert (len(d),F(z,4000**2)) == ((32,F(66033,160000)) if lag==0 else (2,F(-7,2000000)) if lag in (1,m-1) else (0,F(0)))
            assert sum(evolved[u][1]*base[u][0]-evolved[u][0]*base[u][1] for u in d)==0
            evolved={((3*k+2*l)%M,(4*k+3*l)%M):c for (k,l),c in evolved.items()}
            cov+=1
        assert evolved==base
        err=2*10**4*m*tau+2*10**6*Q*m*tau*tau
        assert err<F(1,10000)
        lower=h*(1-eta*eta*m*beta-F(1,1000))
        assert lower>0
        if m==207:
            assert eta*eta*m*beta < F(62904,100000)
            assert lower>316*10**76
            assert F((316*10**76)**2,207)>48*10**153
    print(f"PASS: {phase_checks} signed parity classes, {cov} exact ordinary Fourier-grid lag controls, four Pell division/error thresholds and strict physical trace/log-energy constants.")
if __name__=='__main__':
    run()
