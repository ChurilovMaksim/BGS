"""Exact rational finite guards for vector and normalization formulas.
Real examples are a subset of complex normed-space theorem; use l1 bounds
which dominate Euclidean/operator norms, never an inferred actual receipt.
"""
from fractions import Fraction as Q
from itertools import product
from random import Random
import sys
R=Random(307)
def dot(w,v):return sum(a*b for a,b in zip(w,v))
def mv(P,v):return tuple(dot(row,v) for row in P)
def rowmul(w,P):return tuple(dot(w,col) for col in zip(*P))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def l1(v):return sum(abs(x) for x in v)
V=[(Q(1),Q(0)),(Q(0),Q(1)),(Q(3,5),Q(4,5)),(Q(4,5),-Q(3,5)),(-Q(5,13),Q(12,13)),(Q(12,13),Q(5,13))]
count=0
for _ in range(6000):
 wf,wo,vf,vo=(R.choice(V) for _ in range(4))
 P=tuple(tuple(Q(R.randrange(-5,6),R.randrange(1,7)) for _ in range(2)) for _ in range(2))
 d0,d1=dot(wf,vf),dot(wo,vo)
 if d0==0 or d1==0:continue
 n0,n1=dot(wf,mv(P,vf)),dot(wo,mv(P,vo))
 a,b=l1(sub(vo,vf)),l1(sub(wo,wf))
 F,B,G=l1(mv(P,vf)),l1(rowmul(wf,P)),sum(l1(r) for r in P)
 C,L=abs(n0/d0),abs(d1)
 upper_num=b*F+a*B+a*b*G
 if not dot(vo,vo)==dot(wf,wf)==1:raise ValueError('not unit')
 if not abs(n1-n0)<=upper_num:raise ValueError('numerator')
 if not abs(d1-d0)<=a+b:raise ValueError('overlap')
 if not abs(n1/d1-n0/d0)<=(upper_num+C*(a+b))/L:raise ValueError('quotient')
 count+=1
# Gaussian rational powers with l1 upper bound for norm of q−1.
def add(z,w):return(z[0]+w[0],z[1]+w[1])
def mul(z,w):return(z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def nsq(z):return z[0]**2+z[1]**2
scount=0
for a,b in product(range(-5,6),repeat=2):
 q=(Q(1)+Q(a,16),Q(b,16));e=Q(abs(a)+abs(b),16)
 p=(Q(1),Q(0))
 for n in range(55):
  d=add(p,(-1,0));bound=(1+e)**n-1
  if not nsq(d)<=bound**2:raise ValueError('power difference')
  p=mul(p,q);scount+=1
print('PASS exact real rational vector quotient',count,'Gaussian rational powers',scount,'optimize',sys.flags.optimize)
