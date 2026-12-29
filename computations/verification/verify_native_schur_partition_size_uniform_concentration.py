#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction
import random
import mpmath as mp
mp.mp.dps=55

def main():
    rng=random.Random(2431)
    blocks=0; mgfs=0; increments=0
    for _ in range(120):
        n=rng.randrange(2,17); kmax=rng.randrange(2,18)
        q=Fraction(rng.randrange(5,14),15)
        B=rng.randrange(2,200); raw=[]
        for k in range(kmax):
            mass_left=B
            for j in range(n):
                u=rng.randrange(mass_left+1)
                raw.append(u)
                mass_left-=u
        for j in range(4):
            lhs=sum((m+1)**j*q**(m+1)*v for m,v in enumerate(raw))
            rhs=B*n**j*sum((k+1)**j*q**(k*n) for k in range(kmax))
            assert lhs<=rhs
            blocks+=1
    for case in range(320):
        n=rng.randrange(2,30); a=mp.mpf(rng.randrange(2,50))/10
        s=mp.mpf(rng.randrange(-100,101))/100*a*n/2
        masses=[mp.mpf(rng.randrange(n*n+1)) for m in range(1,4*n+1)]
        lhs=sum(mp.exp(-a*m/n)*v/m*(mp.expm1(s*m/n**2)-s*m/n**2)
                for m,v in enumerate(masses,1))
        rhs=s*s/(2*n**4)*sum(m*mp.exp(-a*m/(2*n))*v for m,v in enumerate(masses,1))
        assert -mp.mpf('1e-45')<=lhs<=rhs+mp.mpf('1e-45')
        mgfs+=1
        if case>=32: continue
        # Integrate marked intervals independently: initial tail and disjoint increments
        # must add exactly to the complete count mean and variance.
        a1=a+mp.mpf('.7'); cut=a+mp.mpf('.2')
        variance=0; expected=0
        for m,v in enumerate(masses,1):
            means=[v*mp.exp(-a1*m/n)/m,
                   mp.quad(lambda u: v/n*mp.exp(-u*m/n),[cut,a1]),
                   mp.quad(lambda u: v/n*mp.exp(-u*m/n),[a,cut])]
            target=v*mp.exp(-a*m/n)/m
            assert abs(sum(means)-target)<mp.mpf('1e-45')*max(1,target)
            expected+=m*sum(means)/n**2
            variance+=m*m*sum(means)/n**4
            increments+=1
        close_mu=sum(mp.exp(-a*m/n)*v/n**2 for m,v in enumerate(masses,1))
        close_var=sum(m*mp.exp(-a*m/n)*v/n**4 for m,v in enumerate(masses,1))
        assert abs(expected-close_mu)<mp.mpf('1e-45')*max(1,close_mu)
        assert abs(variance-close_var)<mp.mpf('1e-45')*max(1,close_var)
    print(f'PASS {blocks} exact rational weighted block bounds, {mgfs} centered mgf tests, {increments} marked intensity decompositions')
if __name__=='__main__':
    main()
