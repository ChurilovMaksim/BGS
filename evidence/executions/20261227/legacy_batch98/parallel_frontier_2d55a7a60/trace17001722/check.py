from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import isqrt
nchecks=0
def ck(x):
 global nchecks
 if not x: raise RuntimeError(nchecks)
 nchecks+=1
p=41
def mul(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(A,v): return tuple(sum(A[i][k]*v[k] for k in range(2)) for i in range(2))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def pw(A,m):
 I=((1,0),(0,1))
 while m:
  if m%2:I=mul(I,A)
  A=mul(A,A);m//=2
 return I
T=((3,2),(4,3)); L=((3,-4),(-2,3)); J=((0,1),(-1,0))
ck(mul(T,J)==mul(J,L))
ck(det(L)==1)
# Two-ended mesh divisibility, even and odd.
c=[0,1]
for _ in range(30):c.append(6*c[-1]-c[-2])
d=[1]
for t in range(1,31):d.append(d[-1]+(6*c[t]-2*c[t-1]))
for m in range(1,60):
 q=c[m//2] if m%2==0 else d[m//2]
 A=pw(L,m);Am=tuple(tuple(A[i][j]-(i==j) for j in range(2)) for i in range(2))
 ck(all(x%q==0 for row in Am for x in row))
 ck(abs(det(Am))%q**2==0)
# Exact small finite mesh carrier and raw innovation gauge reindex.
for den in (3,5,7,9,11):
 for r in product(range(den),repeat=2):
  nr=mv(T,r)
  for a,b in [((0,0),(1,-2)),((1,2),(-2,1)),((-3,1),(2,2))]:
   # fractional real offsets obtained by subtracting real centers
   u=tuple(F(a[i])-F(r[i],den) for i in range(2))
   v=tuple(F(b[i])-F(nr[i],den) for i in range(2))
   z=tuple(v[i]-mv(T,u)[i] for i in range(2))
   ck(z==tuple(b[i]-mv(T,a)[i] for i in range(2)))
   s=(F(1,13),F(2,17)); t=mv(tuple(zip(*T)),s)
   ck(sum(z[i]*s[i] for i in range(2))==sum(v[i]*s[i]-u[i]*t[i] for i in range(2)))
# Phase recurrence integer, odd modulus determinant detection and period lifting.
for N in (3,5,7,9,11,41,81):
 for x,y in product(range(min(N,11)),repeat=2):
  vals=[]
  for j in range(5):
   a,b=mv(pw(T,j),(1,0));vals.append(a*y-b*x)
  ck(all(vals[j+1]-6*vals[j]+vals[j-1]==0 for j in range(1,4)))
  ck((vals[0]%N==vals[1]%N==0)==(x%N==y%N==0))
r=17
for s in range(1,45):
 q=p**s
 if s>1:r=next(r+i*(q//p) for i in range(p) if (r+i*(q//p))**2%q==2)
 mu=(3+2*r)%q; P=5*p**(s-1)
 ck(pow(mu,P,q)==1 and pow(mu,P//5,q)!=1)
 if s>1:ck(pow(mu,P//p,q)!=1)
# Primitive stationary root count, exact discriminant layer test on p,p²
for A,B in [(1,1),(1,0),(0,1),(41,1),(1,41),(2,7),(5,11),(-4,1)]:
 for h in range(41):
  for s in (1,2):
   q=p**s
   roots=[u for u in range(q) if u%p and (A*u*u+h*u-B)%q==0]
   if A%p==0 or B%p==0:ck(len(roots)<=1)
   else:
    D=h*h+4*A*B; d=0
    while d<s and D%p**(d+1)==0:d+=1
    ck(len(roots)**2<=4*p**d)
# Additive pair / difference identities and counting examples.
N=p**2; mu=119
for length in (8,20,41,100):
 U=[pow(mu,j,N) for j in range(length)]
 arc=[(u,pow(u,-1,N)) for u in U]
 C=Counter(((a-c)%N,(b-d)%N) for a,b in arc for c,d in arc)
 E=sum(v*v for v in C.values())
 ck(E<=2*length**2+F(p,5)*(1+16*2)*length**3/N)
for j in range(4,200):
 a=[min(i,j-i) for i in range(j+1)]
 ck(j*j*sum((a[i+1]-a[i])**2 for i in range(j))<=64*sum(x*x for x in a))
# Exact rational large-N finite budgets and Gibbs secant.
ck(F(8,1000)+585*F(1,10**80)<F(801,100000))
ck(F(1,1000)+2*F(801,100000)<F(1,50))
ck(F(1,40)+200*F(1,10**80)<F(1,30))
ck(F(898,1000)-F(1,8)*F(903,1000)**32-F(7,8)*F(903,1000)**40-F(1,128)>F(8706,10000))
for s in range(34,45):
 N=p**s; beta=F(N,10**80);m0=F(5*N,4)
 c=F(46,1000) if s==34 else F(2000)/(beta**2*m0)
 L0=10**42 if s<=41 else 15*10**40
 ck(0<c<=F(46,1000))
 ck(L0*L0>N and L0<5*p**(s-1))
 # Square root free bound for (sqrt(a)+sqrt(b))² < target
 A=(F("2.00002") if s<=41 else F("2.006"))*c/F(".405")
 B=F("16.8")**2*L0**2*beta**4*c
 target=F(".228") if s<=41 else F(".094")
 ck(target>A+B and (target-A-B)**2>4*A*B)
ck(F(2)*F(55,41)*F(1650797,4000000)==F(18158767,16400000))
ck(F(4)/F(18158767,16400000)==F(65600000,18158767))
print(f'{nchecks} independent exact guards passed')
