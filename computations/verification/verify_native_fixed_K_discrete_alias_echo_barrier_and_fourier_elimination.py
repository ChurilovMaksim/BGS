#!/usr/bin/env python3
"""Finite fixed-K arithmetic alias, exact phase projector trace and literal two-stripe displacement lower controls.
No discrete classical spectral gap or native near-survivor construction."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from fractions import Fraction
import numpy as np
import math,json,random

def W(n,a,b):
    x=np.arange(n);M=np.zeros((n,n),complex);M[x,(x+a)%n]=np.exp(2j*np.pi*b*(x+a/2)/n);return M

def alias():
    cases=0;worst=0.
    for K in (3,5,7,9,15,21,41,101):
        for c in range(-K//2+1,K//2+1):
            for k in (c,c+K,c-K,c+2*K,0,1,-1):
                disc=np.mean(np.exp(2j*np.pi*(k-c)*np.arange(K)/K));want=1 if (k-c)%K==0 else 0;assert abs(disc-want)<1e-10
                continuous=int(k==c);assert want>=continuous;cases+=1
        f=np.mean(np.exp(2j*np.pi*K*np.arange(K)/K));assert abs(f-1)<1e-12;worst=max(worst,abs(f-1))
    return cases,worst

def projector():
    rng=np.random.default_rng(591);ct=0;worst=0.
    for K in (3,5,7):
        for h in (3,5,9,15):
            N=K*h
            for c in range(K):
                P=np.diag((np.arange(N)%K==c).astype(float));assert np.trace(P)==h
                for _ in range(10):
                    a,b=(int(z) for z in rng.integers(-h+1,h,size=2));f=W(N,a,b);v=np.trace(P@f)/h;target=int(a==0 and b==0);assert abs(v-target)<1e-11;worst=max(worst,abs(v-target));ct+=1
    return ct,worst

def calibration():
    ct=0
    for K in (3,5,7,9,15,21,41):
        for powers in range(1,31):
            N=K**powers
            for j in (1,2,3,7,max(1,powers-2)):
                val=Fraction(N,K**(j+1));assert (val<=1)==(powers<=j+1);ct+=1
    return ct

def stripes():
    def cross(a,b):return a[0]*b[1]-a[1]*b[0]
    w=(-4,3);l1=(7,-5);l2=(3,-2);assert abs(cross(l1,l2))==1 and abs(cross(w,l1))==abs(cross(w,l2))==1
    c=0
    for v in product(range(-80,81),repeat=2):
        if v==(0,0):continue
        m=max(abs(cross(v,l1)),abs(cross(v,l2)));assert 400*m*m>=v[0]*v[0]+v[1]*v[1];c+=1
    for K in range(3,5000):assert 2*math.sin(math.pi/K)>=4/K
    tau=Fraction(1,10**80);M=10**16;assert Fraction(1,2000)*tau-200*M*M*tau*tau>tau/4000
    return c,4997
if __name__=='__main__':
    a,b=alias();c,d=projector();e=calibration();f,g=stripes();print(json.dumps({'exact_discrete_alias_cases':a,'max_alias_defect':b,'exact_initial_projector_trace_modes':c,'max_projector_trace_defect':d,'fixed_order_calibration_cases':e,'literal_stripe_integer_pairings':f,'chord_lower_cases':g,'status':'PASS'},sort_keys=True));print('PASS: narrow arithmetic and exact projector controls only; no fixed-K discrete gap claimed.')
