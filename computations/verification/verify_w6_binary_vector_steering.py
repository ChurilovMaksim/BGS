#!/usr/bin/env python3
"""Independent exact piecewise-linear degree-one, dyadic cache and literal scalar W6 geometry controls."""
if not __debug__: raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as Q
from itertools import product
from math import sqrt,sin,cos,pi
from functools import lru_cache
from collections import Counter
import json
cnt=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    cnt[s]+=1
# Noninjective steering. Extending two piecewise-linear paths by integral translations
# gives (x+h(y),y+h(x)), h a 1-periodic triangle of BOTH steep signs, so no inverse-Jacobian argument.
def piece(i):
    s=Q(3,2) if i%2==0 else Q(-3,2)
    y0=Q(0) if i%2==0 else Q(3,4)
    return s,y0-s*Q(i,2)
many=False
for a,b in product([Q(i,9)for i in range(-4,14)],repeat=2):
 n=0
 for i,j in product(range(-4,5),repeat=2):
    u,v=piece(i);h,k=piece(j);det=1-h*u
    x=(a-k-h*(b-v))/det;y=(b-v-u*(a-k))/det
    if Q(i,2)<=x<=Q(i+1,2) and Q(j,2)<=y<=Q(j+1,2):
       ck(x+h*y+k==a and y+u*x+v==b,'exact-nonsmooth-steering-preimage')
       n+=1
 ck(n>0,'noncontractive-degree-one-surjective-test');many|=n>1
ck(many,'local-injectivity-unnecessary')
for J in range(1,11):
 mask={sum(d*2**j for j,d in enumerate(bits))for bits in product((0,1),repeat=J)}
 ck(mask==set(range(2**J)),'all-binary-subsets-not-only-prefix')
for d,J in ((1,9),(2,5),(3,3)):
 grid={tuple(sum(((mask>>(i*J+j))&1)*2**j for j in range(J))for i in range(d))for mask in range(2**(d*J))}
 ck(len(grid)==2**(d*J) and all(0<=x<2**J for z in grid for x in z),'joint-binary-vector-atoms')
# A bounded part of an irrational line with dense total span is far from filling its closure.
for t in [Q(i,1000)for i in range(-577,578)]:
 ck(abs(float(t))>.19 or abs(float(t)*sqrt(2))<.28,'irrational-span-zero-radius-assumption-fails')
# Actual native integer matrix and exact periodic Green inverse.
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
def arcC(t):
 u=t.numerator;D=t.denominator;l=3+2*sqrt(2);S=0
 for j in range(-25,26):
    v=(mv(power(j),(u,0))[0]%D)/D;s=(.5 if j<0 else -.5)*l**(-abs(j))
    S+=cos(2*pi*(v+s))-cos(2*pi*v)
 return S
def orbit(x,D,m):
 v=x;g=0.0;least=0
 for j in range(m):
    if j and v==x and not least:least=j
    g+=cos(2*pi*(v[0]/D));v=tuple(z%D for z in mv(L,v))
 ck(v==x and not least,'all-subset-native-exact-least-period')
 return g
for m,K,J,a in ((1009,41,4,12),(3011,3011,5,20)):
 z=[(0,0)]*m
 a0,b0,c0,d0=power(m);a0-=1;d0-=1;det=a0*d0-b0*c0;D=abs(det)
 B=tuple((1 if det>0 else -1)*x for x in (d0,-b0,-c0,a0))
 ym=(B[0]%D,B[2]%D);offset=[]
 for j in range(1,J+1):
    t0=4*a*j;lo=Q(0);hi=Q(1,2);tar=2**(-j)/K
    for _ in range(71):
       md=(lo+hi)/2
       if arcC(md)<tar:lo=md
       else:hi=md
    t=(lo+hi)/2;Qd=t.denominator;w=tuple(v%Qd for v in mv(power(-a),(t.numerator,0)))
    for k in range(t0-a,t0+a+1):
       u,v=mv(L,w);z[k]=(u//Qd,v//Qd);w=(u%Qd,v%Qd)
    offset.append(mv(power(-t0),ym))
 v=(0,0)
 for t in z:
    x,y=mv(L,v);v=x+t[0],y+t[1]
 base=tuple(x%D for x in mv(B,v));G=orbit(base,D,m)
 for bits in product((0,1),repeat=J):
    q=tuple((base[a]+sum(s*e[a] for s,e in zip(bits,offset)))%D for a in range(2))
    ans=orbit(q,D,m);want=sum(s*2**(-j)for j,s in enumerate(bits,1));dev=abs((K*(ans-G)-want+.5)%1-.5)
    ck(dev<.0004,'actual-physical-harmonic-all-optional-binary-subsets')
print(json.dumps(dict(sorted(cnt.items())),indent=2))
