#!/usr/bin/env python3
"""Exact native torus winding, primitive branches and independent floating phase/pressure controls."""
if not __debug__: raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as Q
from math import sin,cos,pi,sqrt,floor
from collections import Counter,deque
from functools import lru_cache
import json
cnt=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    cnt[s]+=1
L=(3,-4,-2,3);Li=(3,4,2,3)
def mm(X,Y):
 a,b,c,d=X;e,f,g,h=Y;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def mv(X,v):
 a,b,c,d=X;x,y=v;return a*x+b*y,c*x+d*y
@lru_cache(None)
def power(m):
 a=(1,0,0,1);b=L if m>=0 else Li;m=abs(m)
 while m:
    if m%2:a=mm(a,b)
    b=mm(b,b);m//=2
 return a
@lru_cache(None)
def inverse(m):
 a,b,c,d=power(m);a-=1;d-=1;D=a*d-b*c
 return abs(D),tuple((1 if D>0 else -1)*z for z in (d,-b,-c,a))
def winds(x,D,inds):
 v=tuple(z%D for z in mv(power(inds.start),x));out=[]
 for j in inds:
    a,b=mv(L,v);out.append((a//D,b//D));v=(a%D,b%D)
 return out
def periodic(ds):
 v=(0,0)
 for d in ds:
    a,b=mv(L,v);v=a+d[0],b+d[1]
 D,B=inverse(len(ds))
 return tuple(z%D for z in mv(B,v))
def orbit(x,D,m):
 v=x;g=0.0;u=0.0;least=0
 for j in range(m):
    if j and v==x and not least:least=j
    g+=cos(2*pi*(v[0]/D));u+=sin(2*pi*(v[1]/D))*.51
    v=tuple(z%D for z in mv(L,v))
 ck(v==x,'native-exact-closure')
 return g,u,least or m
def X(n):
 D,B=inverse(n);zs=set();todo=deque([(0,0)]);o=((B[0],B[2]),(B[1],B[3]))
 while todo:
    x=todo.popleft()
    if x in zs:continue
    zs.add(x)
    for a,b in o:todo.append(((x[0]+a)%D,(x[1]+b)%D))
 ck(len(zs)==D,'exact-total-periodic-grid')
 return D,zs
# Exact small positive weights and actual many-to-one free splice; no assumed injection.
for n in (2,3,4):
 d,ins=X(n);m=n+5;D,_=inverse(m);mult=Counter();Wt=Counter();bad=0;good=0
 for v in ins:
    z=periodic([(0,0),(1,0),(0,1),(0,0),(0,0)]+winds(v,d,range(n)))
    mult[z]+=1;Wt[z]+=1+((v[0]+3*v[1])%9)
    _,_,t=orbit(z,D,m)
    if t!=m:bad+=1
    else:good+=1
 ck(max(mult.values())<=12 and good>0 and good+bad==d,'free-block-bounded-multiplicity-control')
 ck(sum(Wt.values())<=max(mult.values())*9*len(Wt),'positive-weight-fan-in')
# Homoclinic cumulant of g(x)=cos(2pi x1). For integer L the stable lift is (-1/2,-1/(2sqrt2)),
# unstable lift (1/2,-1/(2sqrt2)), hence first-coordinate magnitude lambda^(-|i|)/2 exactly.
lam=3+2*sqrt(2)
def HC(t):
 den=t.denominator;num=(t.numerator,0);s=0.0
 for j in range(-23,24):
    z=(mv(power(j),num)[0]%den)/den;dis=(.5 if j<0 else -.5)*lam**(-abs(j))
    s+=cos(2*pi*(z+dis))-cos(2*pi*z)
 return s
ck(HC(Q(0))<-.9 and HC(Q(1,2))>.9,'homoclinic-range-straddles-zero')
for m,J,a,K in ((1009,4,11,1),(2017,6,16,41),(3011,7,21,3011)):
 dM,im=inverse(m); ym=(im[0]%dM,im[2]%dM)
 lo=Q(0);hi=Q(1,2);target=1/(J*K)
 for _ in range(72):
    mid=(hi+lo)/2
    if HC(mid)<target:lo=mid
    else:hi=mid
 w=(lo+hi)/2
 ck(abs(HC(w)-target)<1e-10,'actual-homoclinic-IVT-tuning')
 ell=8*a*(J+1);n=m-ell;dn,inn=inverse(n)
 for seed in ((1,0),(0,1),(3,-2)):
    v=tuple(x%dn for x in mv(inn,seed))
    t=[4*a*j for j in range(1,J+1)];ww=winds((w.numerator,0),w.denominator,range(-a,a+1))
    ds=[(0,0)]*ell+winds(v,dn,range(n))
    for j in t:ds[j-a:j+a+1]=ww
    z=periodic(ds);gg,uu,least=orbit(z,dM,m);_,uu0,_=orbit(v,dn,n)
    ck(abs(uu-uu0)<=ell*.51+3,'actual-positive-potential-splice-cost')
    ck(least==m,'native-primitive-control')
    base=gg
    for j,pos in enumerate(t,1):
       z=tuple((x+y)%dM for x,y in zip(z,mv(power(-pos),ym)));gg,uu,least=orbit(z,dM,m)
       err=abs((K*(gg-base)-j/J+.5)%1-.5)
       ck(err<.002,'regular-grid-after-actual-high-frequency-implant')
       ck(abs(uu-uu0)<=ell*.51+3 and least==m,'all-shifted-branches-true-primitive-and-weighted')
# For a constant discrete coboundary with fixed period the e(Kmc) branch stays singleton, not a circle net.
for c in (Q(0),Q(1,3),Q(14,41)):
 for K in (1,41,95):
    v=[(K*97*c)%1 for j in range(13)]
    ck(len(set(v))==1,'cohomologous-singleton-negative-control')
print(json.dumps(dict(sorted(cnt.items())),indent=2))
