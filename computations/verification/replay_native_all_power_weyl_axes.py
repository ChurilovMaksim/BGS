#!/usr/bin/env python3
"""Finite raw-Weyl coefficient and exceptional-seven guards; no spectral computation."""
from itertools import product

R4 = {0:4, 1:2, -1:2, 7:-2, -7:-2, 6:-1, -6:-1, 8:-1, -8:-1}
EXPECTED = [(1900,-15,-6,-8),(100,-35,-12,-16),(0,0,0,0),(100,-30,-12,-16)]
def kick(k,l):
    r = R4.get(k,0)
    if l:
        return -3*r,-4*l*r
    return (2000*(abs(k)==7)+100*r-400*(k==0),
            -5*(R4.get(k-1,0)-R4.get(k+1,0)))
def coefficient(n,k0,l0):
    re=im=0
    for k,l in product(range(-9,10), (-1,0,1)):
        if (k%n,l%n)==(k0,l0):
            a,b=kick(k,l)
            re+=a
            im+=b
    return re,im
for n in range(3,38,2):
    got=(*coefficient(n,1,0),*coefficient(n,0,1))
    want=EXPECTED[(n-3)//2] if n<11 else (200,-20,-12,-16)
    if got!=want:
        raise RuntimeError((n,got,want))
v=[(q,p) for q,p in product(range(7),repeat=2)]
def T(x):
    q,p=x
    return ((3*q+2*p)%7,(4*q+3*p)%7)
for x in v:
    if T(T(T(x)))!=x or ((T(x)==x or T(T(x))==x) and x!=(0,0)):
        raise RuntimeError(x)
print("PASS: raw axis Fourier coefficients at 18 odd sizes; all 49 exceptional bare labels")
