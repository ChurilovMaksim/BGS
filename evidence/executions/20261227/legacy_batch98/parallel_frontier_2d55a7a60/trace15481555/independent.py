from fractions import Fraction as Q
from itertools import product
from math import comb
# exact integer two-hit and bounded scalar variance moment
n=0
for k in range(1001):
 assert 0<=comb(k,2)-(k>=2)<=2*comb(k,3);n+=1
for a in range(101):
 d=Q(a,100)
 c=1-d
 v=2*((Q(1,2)+d/2)**3-2*Q(1,2)**3+(Q(1,2)-d/2)**3)/3
 assert v==d*d/2
 assert (1-c)**2/2==d*d/2;n+=1
# Fejer exact sum via finite coefficient rational arithmetic
for k in range(1,301):
 s=sum((1-Q(abs(a),k))**2 for a in range(-k+1,k))
 assert s==Q(2*k*k+1,3*k);n+=1
# static Cayley determinant scalar real radial identity: complex rational representation
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def neg(a):return(-a[0],-a[1])
def sub(a,b):return add(a,neg(b))
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def abs2(a):return a[0]**2+a[1]**2
def inv(a):return(a[0]/abs2(a),-a[1]/abs2(a))
one=(Q(1),Q(0))
for t,s in product(range(-10,11),repeat=2):
 t=Q(t,7); s=Q(s,9)
 lam=((1-t*t)/(1+t*t),2*t/(1+t*t))
 z=mul((Q(2,3),Q(0)),((1-s*s)/(1+s*s),2*s/(1+s*s)))
 f=mul(sub(one,lam),inv(sub(one,mul(z,lam))))
 assert 2*mul(sub(one,z),f)[0]==(1-abs2(z))*abs2(f);n+=1
# Chordal discriminant fixed local extreme pair ranks, elementary combinatorial count
for k in range(8,501):
 lo=(k+3)//4;hi=k//2
 pairs=sum(k-l for l in range(lo,hi+1))
 assert pairs>=Q(k*k,16);n+=1
# Phase lattice finite deficit exact
assert 1-Q(3585,100000)*Q(41,5)==Q(70603,100000)
print("independent exact guards",n)
