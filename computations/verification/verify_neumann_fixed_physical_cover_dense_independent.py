#!/usr/bin/env python3
"""Independent exact finite arithmetic controls for the arithmetic-cover candidate.
No approximation of physical tau=1e-80 by machine-power spectral data.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import gcd
p=41
# Character CRT exponential phase equality in Q/Z, including ordinary Weyl sign.
crt=0
for L in (3,5,7,9,11,15,21,43):
 assert gcd(p,L)==1;N=p*L;rp=pow(L,-1,p);rL=pow(p,-1,L)
 for a,b,x in product((-83,-41,-9,-1,0,1,7,41,83),(-42,-1,0,1,42),(-21,-1,0,1,21)):
  raw=F(a*(x+pow(2,-1,N)*b),N)
  split=F(rp*a*(x+pow(2,-1,p)*b),p)+F(rL*a*(x+pow(2,-1,L)*b),L)
  assert (raw-split).denominator==1
  if a%p==0 and b%p==0:assert F(rp*a*(x+pow(2,-1,p)*b),p).denominator==1
  crt+=1
# Full actual character permutation -opposite orbits, fixed multiplicities.
def CinvT(a,b):return ((3*a-4*b)%p,(-2*a+3*b)%p)
labels=set(product(range(p),repeat=2));unseen=set(labels);orbits=[]
while unseen:
 a=min(unseen);o=[];z=a
 while z not in o:o.append(z);z=CinvT(*z)
 assert z==a;orbits.append(frozenset(o));unseen.difference_update(o)
counts=Counter(map(len,orbits));assert counts=={1:1,5:336}
assert sum(1 for o in orbits if o==frozenset(((-a)%p,(-b)%p)for a,b in o))==1
os=set(orbits)
for o in orbits:assert frozenset(((-a)%p,(-b)%p)for a,b in o)in os
# Modular cocycle exactly trivial for primary H and centralization of p-modes.
ramified=0
for n in range(2,5):
 N=p**n;b=N//p;h=pow(2,-1,N)
 for w,z in product(((0,0),(1,0),(0,1),(1,1),(40,40),(12,17)),repeat=2):
  d=w[0]*z[1]-w[1]*z[0];assert (h*b*b*d)%N==0;assert (p*b*d)%N==0
  ramified+=1
# Centralizer full exact integer commutation symbolic coefficients on a box.
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j]for k in range(2))for j in range(2))for i in range(2))
S=((3,4),(2,3));J=((0,1),(-1,0));A=((2,1),(1,2));I=((1,0),(0,1))
def tr(A):return A[0][0]+A[1][1]
assert tr(mul(mul(S,J),A))==-4 and tr(mul(S,J))==-2
centr=0
for a,b,c,d in product(range(-5,6),repeat=4):
 T=((a,b),(c,d))
 assert (mul(S,T)==mul(T,S))==(d==a and b==2*c)
 if a*d-b*c in (-1,1) and mul(S,T)==mul(T,S):
  if T not in (I,((-1,0),(0,-1))):assert a*a-2*c*c in (-1,1) and c!=0
 centr+=1
# All rational margins using pi between 3 and 7/2; no underflow.
tau=F(1,10**80);B=300;L0=200000;assert 7*26896< L0
assert F(7*L0*B,2)<3*10**8
assert F(57*L0*B,2)<2*10**9
assert 14*L0**2*tau*tau<8*3*p*p*tau
Amin=6*p*p*tau;Amax=7*p*p*tau;assert 0<Amin<=Amax<F(1,10)
assert 2*Amin-3*Amax*Amax-Amax**3/3>0
assert F(p,14)*tau>3*10**8*tau*tau and F(2*p,7)*tau>6*10**8*tau*tau
assert tau/14>2*10**9*tau*tau and F(2,7)*tau>4*10**9*tau*tau
margin=F(1,4)-F(1,2*p*p)-F(4,1000);assert margin>F(24,100)
# Primary transformed support exclusion including both signs.
C=((3,2),(4,3));u={(1,0),(0,1),(2,0),(1,1)};target={(1,0),(0,1),(2,0)};v={(C[0][0]*x+C[0][1]*y,C[1][0]*x+C[1][1]*y)for x,y in u};assert v=={(3,4),(2,3),(6,8),(5,7)};assert not v&target
print('CRT exact phase tests',crt,'character orbits',len(orbits),'ramified cocycle tests',ramified,'centralizer integer tests',centr,'rational margins PASS')
