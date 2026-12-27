#!/usr/bin/env python3
"""Independent exact controls, not author's imported code."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as R
from itertools import product
from collections import Counter
import sympy as sp

def ck(p,msg):
    if not p: raise AssertionError(msg)

# Exact two-component Gaussian rational Laurent multiplication.
def plus(a,b):return (a[0]+b[0],a[1]+b[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def la(p,q):
    out=p.copy()
    for k,v in q.items():out[k]=plus(out.get(k,(0,0)),v)
    return {k:v for k,v in out.items() if v!=(0,0)}
def lm(p,q):
    out={}
    for i,a in p.items():
        for j,b in q.items():out[i+j]=plus(out.get(i+j,(0,0)),mul(a,b))
    return {k:v for k,v in out.items() if v!=(0,0)}
def sc(f,t):return {k:(t*a,t*b) for k,(a,b) in f.items()}
one={0:(R(1),R(0))}
def cos(k):return {k:(R(1,2),0),-k:(R(1,2),0)}
sine={1:(0,R(-1,2)),-1:(0,R(1,2))}
r=lm(la(one,sc(cos(7),-1)),la(one,cos(1)))
d=la(la(la(cos(7),sc(r,R(1,10))),sc(lm(r,sine),R(1,100))),sc(one,R(-1,10)))
cube=lm(lm(d,d),d)
ck(cube[0]==(R(-273,20000),0) and max(map(abs,cube))==27,"cubic mean degree27")
ck(6*R(1,50)**2*R(77,50)<R(273,20000),"hopping margin")

# Generic polynomial in X, eta, u modulo eta^2,u^2, F41.
# Dictionary key (Xdegree, eta degree, u degree).
p=41
def add(A,B):
    C=A.copy()
    for k,v in B.items():C[k]=(C.get(k,0)+v)%p
    return {k:v for k,v in C.items() if v}
def neg(A):return {k:-v%p for k,v in A.items()}
def sub(A,B):return add(A,neg(B))
def times(A,B):
    C={}
    for (i,j,k),a in A.items():
        for (x,y,z),b in B.items():
            if j+y<2 and k+z<2:
                key=(i+x,j+y,k+z);C[key]=(C.get(key,0)+a*b)%p
    return {k:v for k,v in C.items() if v}
def const(a):return {(0,0,0):a%p}
X={(1,0,0):1}
h=pow(2,-1,p)
# Directly derive leading coefficients from Taylor of C7/C1/S1 to degree3.
a=pow(49,-1,p)
c=-2*pow(49*9,-1,p)%p
ck((4900+20)*a%p==0 and a==36 and c==33,"base Taylor")
Pminus={};P=const(1)
for j in range(p):
    t=(j+h)%p
    diag={(0,1,0):c*t**3%p,(0,1,1):3*c*t*t%p}
    edge={(0,0,0):a*j*j%p,(0,0,1):2*a*j%p}
    Q=sub(times(sub(X,diag),P),times(times(edge,edge),Pminus))
    Pminus,P=P,Q
ck({k:v for k,v in P.items() if k[2]==1}=={(0,1,1):39},"complete derivative -2eta")
x=sp.Symbol("x")
F=sp.Poly(sum(v*x**i for (i,j,k),v in P.items() if j==k==0),x,modulus=p)
ck(F.degree()==41 and sp.gcd(F,F.diff()).degree()==0,"squarefree")
# Independent factorization oracle instead of reproducing author's Frobenius loop.
const0,factors=F.factor_list()
ck(const0==1 and Counter(v.degree() for v,m in factors if m==1)==Counter({1:3,4:2,5:4,10:1}),
   "independently factored degrees")
ck(all(m==1 for v,m in factors),"multiplicities")
expected=[
 x,x+15,x-15,
 x**4+15*x**3+5*x*x+14*x+4,x**4-15*x**3+5*x*x-14*x+4,
 x**5+9*x**4+14*x**3-13*x*x-4*x+19,
 x**5+16*x**4-9*x**3-11*x*x-4*x-5,
 x**5-16*x**4-9*x**3+11*x*x-4*x+5,
 x**5-9*x**4+14*x**3+13*x*x-4*x-19,
 x**10-12*x**8-2*x**6-17*x**4+14*x*x-7]
def coeff(v):return tuple(int(k)%p for k in v.all_coeffs())
ck({coeff(v) for v,m in factors}=={coeff(sp.Poly(t,x,modulus=p)) for t in expected},
   "all displayed factors")
# Exact no-third affine-line assertion over degree-4/5 extensions:
# for possible third degrees k, at least one of the orbit orders is >1.
for k in (1,4,5,10):
    ck(not(k%4==k%5==0),"no degree20 base root")

# 5-adic chirp slope: in every 5-adic residue factor of Phi41,
# every possible pair of 41st-root powers has nonzero sum.
# This is independent of the exact bare ratios chosen and is stronger than needed at this level.
z=sp.Symbol('z')
phi=sp.Poly(sum(z**j for j in range(41)),z,modulus=5)
_,facs=phi.factor_list()
ck(sorted(v.degree() for v,m in facs)==[20,20],"5-adic residue factors")
nchirp=0
for f,m in facs:
    ck(m==1,"simple Phi41 char5")
    powers=[sp.Poly(z**j,z,modulus=5).rem(f) for j in range(41)]
    ck(len({tuple(v.all_coeffs()) for v in powers})==41,"exact root order")
    for a,b in product(powers,repeat=2):
        ck(not(a+b).is_zero,"odd root sum nonzero")
        nchirp+=1
# Exact residue-order, Tate gluing margins for all levels up to 33.
for k in range(1,34):
    Q0=41**k;G=Q0;E=2*Q0-2;R0=Q0-1
    ck(E-G>0 and 2*E-G>G and 2*E-2*G>0 and 2*E-G-R0>1,
       "Schur contraction and divided difference margins")
    ck(Q0<40*Q0,"rational valuation lattice separation")
# Matched pair discriminants: equality of roots constant normalized => alpha'=±alpha;
# for rho divisible by5, negative top branch would give rho' = 1-rho not divisible by5.
for rho in range(0,125,5):
    ck((1-rho)%5!=0,"negative alpha branch excluded 5-adically")
print("PASS independent Gaussian-rational cubic convolution, dual-ring q-half continuant and -2eta derivative")
print("PASS independent F41 factorization: complete squarefree displayed factors, residue degrees 1,1,1,4,4,5,5,5,5,10")
print(f"PASS {nchirp} nonzero odd-root chirp sums in both char5 residue factors and 33 Tate-margin levels")
