#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import numpy as np
from fractions import Fraction

def norm(a): return float(np.linalg.norm(a,2))

def run_case(n,k,case,local):
    rg=np.random.default_rng(5500+n*100+k*10+case)
    h=.002 if case%2 else .0004
    q=.32
    L=35 if local else 70
    o=[]; inn=[]; entries=[]; exits=[]; steps=[]
    def scaled(shape,level):
        Z=rg.normal(size=shape)+1j*rg.normal(size=shape)
        return level*Z/norm(Z)
    for _ in range(L):
        B=np.linalg.qr(rg.normal(size=(n,n))+1j*rg.normal(size=(n,n)))[0]
        if local:B*=.37
        O=B+scaled((n,n),h*.1)
        C=scaled((n,k),h**.5*.23);D=scaled((k,n),h**.5*.23);Q=scaled((k,k),q)
        o.append(B);inn.append(Q);entries.append(D);exits.append(C)
        steps.append(np.block([[O,C],[D,Q]]))
    full=[np.eye(n+k,dtype=complex)]
    F=[np.eye(n,dtype=complex)]
    for S in steps:
        full.append(S@full[-1]);F.append(full[-1][:n,:n])
    count=0
    defects=[]
    for t in range(L):
        exact=o[t]@F[t]
        actual_o=steps[t][:n,:n]
        D=(actual_o-o[t])@F[t]
        innerprod=np.eye(k,dtype=complex)
        for ell in range(2,t+2):
            # For increasing excursion duration, prepend one earlier inner step.
            if ell>2:innerprod=innerprod@inn[t-ell+2]
            X=exits[t]@innerprod@entries[t-ell+1]
            assert norm(X)<=h*.23**2*q**(ell-2)+1e-14
            D+=X@F[t+1-ell]
            count+=1
        exact+=D; defects.append(D)
        assert norm(exact-F[t+1])<1e-10
    # Direct finite variation-of-constants, no recursive self reference in RHS.
    for t in range(1,L+1):
        B=np.eye(n,dtype=complex)
        for j in range(t):B=o[j]@B
        rhs=B.copy()
        after=np.eye(n,dtype=complex)
        for j in range(t-1,-1,-1):
            rhs+=after@defects[j]
            after=after@o[j]
        assert norm(rhs-F[t])<1e-10
    if local:
        # near bare q<physical block decay; check fixed exponential envelope
        assert all(norm(full[j])<=1.5*np.exp(-.6*j) for j in range(1,L+1))
    else:
        assert all(norm(full[j])<=1.5*np.exp(2*h*j) for j in range(1,L+1))
    return count

def arithmetic():
    count=0
    for K in range(1,12):
        h=Fraction(1,1000); C=10
        a=[Fraction(1,2**j) for j in range(1,10)]
        f=[Fraction(1)]
        for n in range(1,35):
            f.append(1+h*sum(a[l-1]*f[j-l] for j in range(1,n+1) for l in range(1,min(j,len(a))+1)))
            assert f[n]<=(1+C*h)**n
            count+=1
    return count

if __name__=='__main__':
    count=0; cases=0
    for n in (2,3,5):
        for k in (1,2):
            for case in range(4):
                for local in (False,True):
                    count+=run_case(n,k,case,local);cases+=1
    a=arithmetic()
    print(f'PASS {cases} varying noncommuting old-word models, {count} primitive excursions and exact renewal checks, {a} exact rational nonlocal recurrence bounds')
