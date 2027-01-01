"""Finite combinatorial Casimir and varying-time cap controls."""
import sys
if sys.flags.optimize:
    raise RuntimeError("Run without -O or -OO; exact assertions are required.")
import json
import math
from fractions import Fraction
import numpy as np
rng=np.random.default_rng(20270101)
column_checks=0
strip_checks=0
histories=0
first_crossing_checks=0
tilt_checks=0
def degree(a,b):
    return sum(a)+sum(b)
def casimir_num(n,a,b):
    return sum(h*(n-h) for h in a+b)
def random_strip(a):
    # For equal column heights delete a suffix of the run, so the new
    # nonincreasing height list is still a partition.
    r=[]
    removed=[]
    i=0
    while i<len(a):
        j=i+1
        while j<len(a) and a[j]==a[i]:
            j+=1
        count=int(rng.integers(0,j-i+1))
        r += [a[i]]*(j-i-count)+[a[i]-1]*count
        removed += [a[i]]*count
        i=j
    r=[h for h in r if h>0]
    assert all(r[i]>=r[i+1] for i in range(len(r)-1))
    return r,removed
for n in (17,41,83,163,401):
    delta=Fraction(1,11)
    for rep in range(90):
        a=sorted(rng.integers(1,n//2+1,size=int(rng.integers(3,60))).tolist(),reverse=True)
        b=sorted(rng.integers(1,n//2+1,size=int(rng.integers(3,60))).tolist(),reverse=True)
        d=degree(a,b); f=casimir_num(n,a,b)
        L=S=Tall=steps=0
        while max(a[0] if a else 0,b[0] if b else 0)>=delta*n:
            if not a or (b and b[0]>a[0]): a,b=b,a
            original=casimir_num(n,a,b); ell=a[0]; a=a[1:]
            r1,del1=random_strip(a); r2,del2=random_strip(b)
            u,v=len(del1),len(del2)
            measured=original-casimir_num(n,r1,r2)
            expected=ell*(n-ell)+sum(n-2*h+1 for h in del1+del2)
            assert measured==expected
            for h in del1+del2:
                assert h*(n-h)-(h-1)*(n-h+1)==n-2*h+1
                assert n-2*h+1>=0
                if h<delta*n: assert Fraction(n-2*h+1,n)>=1-2*delta
                strip_checks+=1
            L+=ell; S+=u+v; Tall+=sum(h>=delta*n for h in del1+del2)
            a,b=r1,r2; steps+=1; column_checks+=1
        D=degree(a,b)
        assert d==L+S+D
        assert Fraction(f,n)>=Fraction(L,2)+(1-2*delta)*(S-Tall)+(1-delta)*D
        assert steps<=Fraction(d,n)/delta
        assert Tall<=steps*Fraction(d,n)/delta
        histories+=1
# Exact spectral traces of odd combs and simple quantile perturbations:
# first-crossing index is a true earlier-mode bound, not a maximizing claim.
for n in (41,101,401,1009):
    for t in (1/math.sqrt(math.log(n)),.7,1.3):
        for kind in (0,1,2,3):
            theta=2*np.pi*(np.arange(n)+.5)/n
            if kind==1: theta+=.21*np.sin(theta)
            if kind==2: theta=2*np.pi*(np.arange(n)%5)/5
            if kind==3: theta=2*np.pi*(np.arange(n)%7)/7
            J=int(np.ceil(4*np.log(n)/t)); j=np.arange(1,J+1)
            p=np.exp(1j*j[:,None]*theta).sum(axis=1)
            phi=np.exp(-t*j/2)*p
            cross=np.flatnonzero(abs(phi)>=n**.25)
            if len(cross):
                k=int(cross[0])
                assert abs(phi[k])>=n**.25 and np.all(abs(phi[:k])<n**.25)
            else:
                assert np.max(abs(phi))<n**.25
            first_crossing_checks+=1
# Deterministic direct cap sums in the tilted exponentially decaying region;
# this checks finite formulas, not asymptotic big-O constants.
for n in (10**4,10**6,10**9,10**12):
    for t in (.22,.7,1.5,math.log(n)**(-.35)):
        j0=int(np.ceil(2*np.log(n)/t)); j=np.arange(1,10*j0+1,dtype=float)
        mu2=np.minimum(1,n**2*np.exp(-t*j)/j)
        cap2=np.minimum(n**2,j*np.exp(t*j))
        for c in (.5-1/np.log(n),1-.2,1-2/np.log(n)):
            r=np.exp(-t*c)
            s=np.sum(2*(r**j)*cap2/(j*(1+r**j)))
            h=np.sum(2*np.exp((1-c)*t*j)*mu2/(1+r**j))
            assert abs(s-h)<=1e-8*max(1,s)
            tilt_checks+=1
print(json.dumps({"iterated_column_surgeries":column_checks,"horizontal_strip_box_casimir_checks":strip_checks,"complete_branch_histories":histories,"actual_first_crossing_spectra":first_crossing_checks,"varying_time_tilt_identity_checks":tilt_checks,"scope":"finite controls only; no empirical proof of limiting TV","seed":20270101},sort_keys=True))
