#!/usr/bin/env python3
"""Exact modular frequency controls and independent dense derivative fixtures."""
import itertools as it
import json
from fractions import Fraction as Q
import numpy as np
from scipy.linalg import expm, svd

def check(x):
    if not x:
        raise ArithmeticError("native coordinate rigidity check failed")

K=(0,-1,1,-6,6,-7,7,-8,8)
rows=0
for n in range(101,502,2):
    inv=pow(4,-1,n)
    freq={(k-3*inv)%n for k in K}
    check(len(freq)==9 and 0 not in freq and not freq&{(-x)%n for x in freq})
    check(all((4*k-3)%n!=0 for k in K))
    extreme=[(k,j) for k,j in it.product(K,repeat=2) if (k-j)%n==16]
    check(extreme==[(8,-8)])
    zero_translation=[b for b in range(n) if (-pow(2,-1,n)*b)%n==0]
    check(zero_translation==[0])
    rows+=1
check(2*Q(-7,25)==Q(-14,25) and Q(-14,25).denominator>1)

def rr(q):
    return (1-np.cos(14*np.pi*q))*(1+np.cos(2*np.pi*q))

cases=[]; checked_maps=0
for n in (101,103,105,117,165,199,251):
    x=np.arange(n)
    y=x[:,None]
    inv2,inv4,inv8=(pow(k,-1,n) for k in (2,4,8))
    mp=((x+inv2)%n)/n; mm=((x-inv2)%n)/n
    c=np.exp(2j*np.pi*((-3*inv8)%n)/n)
    zeta=(-3+4j)/5
    w=np.conj(zeta)*np.exp(2j*np.pi*((-3*inv4*x)%n)/n)*(c*rr(mp)-c.conjugate()*rr(mm))/200
    V=np.exp(2j*np.pi*(inv4*x%n)/n)
    predicted=(w[:,None]*V[None,:]).imag
    A=np.diag(np.cos(14*np.pi*x/n)+rr(x/n)/10+rr(x/n)*np.sin(2*np.pi*x/n)/100-.1).astype(complex)
    A[x,(x+1)%n]=rr(mp)*np.conj(zeta)/200
    A[(x+1)%n,x]=A[x,(x+1)%n].conjugate()
    z=(-inv8*(3*y*y-2*y*x+3*x*x))%n
    M=np.exp(2j*np.pi*z/n)/np.sqrt(n)
    measured=((A@M)/M).imag
    check(np.max(np.abs(predicted-measured))<5e-15)
    u,s,vh=svd(measured,full_matrices=False)
    check(s[1]>.001 and s[2]<1e-12)
    row=np.sum(vh[:2,:]**2,axis=0)
    column=np.sum(u[:,:2]**2,axis=1)
    check(np.max(np.abs(row-2/n))<2e-13)
    check(max(column)-min(column)>0.004)
    match=[]
    for orient,b in it.product((-1,1),range(n)):
        perm=(orient*x+b)%n
        if np.max(np.abs(measured[np.ix_(perm,perm)]-measured))<1e-10:
            match.append((orient,b))
        checked_maps+=1
    check(match==[(1,0)])
    # Numerically verify the actual derivative convention via an independent centered exponential.
    eps=.00005
    plus=expm(1j*eps*A)@M
    minus=expm(-1j*eps*A)@M
    centered=-(n/2)*(np.abs(plus)**2-np.abs(minus)**2)/(2*eps)
    check(np.max(np.abs(centered-measured))<5e-9)
    cases.append(dict(N=n,exact_derivative_rank=2,checked_common_dihedral_maps=2*n,
         projection_nonconstant=True,centered_native_check_tolerance='5e-9'))

print(json.dumps(dict(exact_odd_moduli=rows,coordinate_maps_checked=checked_maps,dense_cases=cases,
    scope='Finite first derivative and cyclotomic arithmetic; not a quantitative fixed-physical symmetry gap.'),indent=2))
