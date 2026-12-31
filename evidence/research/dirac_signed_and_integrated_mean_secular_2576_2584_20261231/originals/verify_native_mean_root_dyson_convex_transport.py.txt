"""Finite constituent controls; not a stochastic/asymptotic proof."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction
from itertools import product
import math
import random
import numpy as np
from scipy.integrate import solve_ivp

rng = random.Random(20261231)
counts = dict(exact_sign=0, ordered_circle=0, adverse_order=0, casimir=0,
              polynomial_and_ode=0, two_body=0, label_bin=0, bad_tail=0)
for a,b,k,l in product(range(-7,8), repeat=4):
    if (a-b)*(k-l)<=0:
        assert a*(k-l)+b*(l-k)==(a-b)*(k-l)
        assert a*(k-l)+b*(l-k)<=0
        counts["exact_sign"]+=1
for n in range(1,151):
    for j in range(n+1):
        assert 4*j*(n-j)+(2*j-n)**2==n*n
        assert Fraction(-j,2)+Fraction(j*(j-1),2*n)+Fraction(j,2*n) == -Fraction(j*(n-j),2*n)
        counts["casimir"]+=1

def kfun(n,u):
    return math.pi/n/math.tan(math.pi*u/n)

def drift(x):
    n=len(x); d=x[:,None]-x[None,:]
    np.fill_diagonal(d,n/2)
    a=np.pi/n/np.tan(np.pi*d/n)
    np.fill_diagonal(a,0)
    return np.sum(a,axis=1)

nrng = np.random.default_rng(20261231)
for n in [2,3,5,7,9,17,31,41]:
    for j in range(350):
        x=np.sort(nrng.uniform(0,n,n))+rng.uniform(-20,20)
        y=np.sort(nrng.uniform(0,n,n))+rng.uniform(-20,20)
        d=x-y; db=drift(x)-drift(y)
        for power in [0,1,3,5]:
            # monotone derivatives exp/sign or odd powers; normalize scale
            gp=(d if power==1 else np.tanh(d) if power==0 else (d/100)**power)
            a=float(gp @ db)
            assert a<=1e-8*(1+np.sum(abs(gp*db)))
            counts["ordered_circle"]+=1
    # crossing the prescribed order, even by only one small gap, defeats sign
    u=.1; v=-.1
    assert (u-v)*(kfun(n,u)-kfun(n,v))>0
    counts["adverse_order"]+=1

err_poly=0; err_mod=0; err_2=0
for n in [2,3,5,7,9,13,17,23]:
    for _ in range(12):
        # strictly ordered gaps, including occasional close teeth; center drift absent
        gaps=nrng.lognormal(0,0.65,n)
        a=np.r_[0,np.cumsum(gaps[:-1])]*n/np.sum(gaps)
        a+=rng.uniform(-n,n)
        for s in [.001,.03,.17,.5]:
            sol=solve_ivp(lambda s,x:drift(x),(0,s),a,method='DOP853',rtol=3e-12,atol=3e-13)
            assert sol.success
            y=sol.y[:,-1]
            assert min(np.diff(y))>0 and y[-1]-y[0]<n
            z0=np.exp(2j*np.pi*a/n); z1=np.exp(2j*np.pi*y/n)
            raw=np.poly(z0)
            heat=raw*np.exp(-2*np.pi**2*s*np.arange(n+1)*(n-np.arange(n+1))/n**2)
            observed=np.poly(z1)
            err=np.max(np.abs(observed-heat))/(1+np.max(np.abs(heat)))
            assert err<2e-8, (n,s,err)
            err_poly=max(err_poly,float(err))
            if n==2:
                g0=a[1]-a[0]; g1=y[1]-y[0]
                chk=abs(math.cos(math.pi*g1/n)-math.cos(math.pi*g0/n)*math.exp(-2*math.pi**2*s/n**2))
                assert chk<1e-8
                err_2=max(err_2,chk);counts["two_body"]+=1
            err_mod=max(err_mod,float(np.max(np.abs(np.abs(z1)-1))))
            counts["polynomial_and_ode"]+=1

# Exact integer label allocation adversaries, including wrapped bins and
# the extreme case in which localization meets every target bin.
for _ in range(14000):
    n=rng.randrange(1,401); J=rng.randrange(1,81)
    good=rng.randrange((n+1)//2,n+1)
    occupancy=[0]*J
    for _ in range(good):
        occupancy[rng.randrange(J)]+=1
    # total occupancy includes external labels, independent of this block
    total=[v+rng.randrange(0,40) for v in occupancy]
    qualifying=sum(v for v,b in zip(occupancy,total) if 4*J*b>=n)
    assert 4*qualifying>=n
    # each nonqualifying bin contributes fewer than n/(4J) labels from block
    assert sum(v for v,b in zip(occupancy,total) if 4*J*b<n)*4<=n
    # exact integer p=2,3,5 count bound before the log estimate:
    for p in (2,3,5):
        RHS=4*(4*J)**(p-1)*sum(v*b**(p-1) for v,b in zip(occupancy,total) if 4*J*b>=n)
        assert n**p<=RHS
    counts["label_bin"]+=1
for j in range(1,150):
    for p in [Fraction(3,2),Fraction(2),Fraction(9,4),Fraction(7),Fraction(13,2)]:
        assert (j+1)*(p-1)-(j+1)*(p+2) == -3*(j+1)
        counts["bad_tail"]+=1
print({"status":"PASS","counts":counts,"max_coefficient_relative_error":err_poly,
       "max_two_body_error":err_2,"max_unit_modulus_error":err_mod})
