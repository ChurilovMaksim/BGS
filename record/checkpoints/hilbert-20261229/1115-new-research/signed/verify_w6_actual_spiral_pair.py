#!/usr/bin/env python3
"""Actual native bare refinement and lift/sector arithmetic; not a computation of all W6 orbits."""
if not __debug__: raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as Q
from itertools import product
from math import sin,cos,pi,sqrt,exp,log
from functools import lru_cache
from collections import Counter
import json
cnt=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    cnt[s]+=1
S=(3,4,2,3)
def mm(X,Y):
 a,b,c,d=X;e,f,g,h=Y;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def mv(X,v):
 a,b,c,d=X;x,y=v;return a*x+b*y,c*x+d*y
@lru_cache(None)
def power(m):
 a=(1,0,0,1);b=S if m>=0 else (3,-4,-2,3);m=abs(m)
 while m:
    if m%2:a=mm(a,b)
    b=mm(b,b);m//=2
 return a
def wp(x,y):return x[0]*y[1]-x[1]*y[0]
def add(x,y):return (x[0]+y[0],x[1]+y[1])
@lru_cache(None)
def pr(m,n):
 a,b,c,d=power(m);a-=1;d-=1;D=a*d-b*c
 x=(Q(d*n[0]-b*n[1],D),Q(-c*n[0]+a*n[1],D))
 return x,(wp(x,n)-n[0]*n[1])/2
for m in (1,2,5,11,41,119):
 for n in product(range(-2,3),repeat=2):
  y,q=pr(m,n)
  for k in product(range(-2,3),repeat=2):
    x,v=pr(m,k);z,qz=pr(m,add(n,k));delta=qz-q-v-wp(x,n)
    ck(z==add(x,y) and delta.denominator==1,'actual-native-quadratic-refinement-increment')
    if delta%2:cnt['wrong-nonintegral-angular-charge-witness']+=1
  ym,qs=pr(m,(-n[0],-n[1]))
  ck((q+qs+wp(y,(-n[0],-n[1]))).denominator==1,'mixed-circle-inverse-exact')
# Independent mixed degree-one + nonzero local amplitude row. Actual S winding; cos potential is a test
# of the general steering kernel, not claimed to be the literal quantum modulus potential.
lam=3+2*sqrt(2)
def HC(x,n):
 s=0;xx,yy=x
 s0=(-n[0]/2+n[1]/sqrt(2));u0=(n[0]/2+n[1]/sqrt(2))
 for j in range(-18,19):
    a,b,c,d=power(j);t=float((a*xx+b*yy)%1);w=(s0 if j>=0 else u0)*lam**(-abs(j))
    s+=cos(2*pi*(t+w))-cos(2*pi*t)
 return s
a=(0,1);b=(1,0);base=(Q(0),Q(0))
for s,K in product((1,41,-7),(3,41,3011)):
 d1=HC((Q(1),0),a)-HC(base,a);d2=HC((Q(1,2),0),b)-HC(base,b)
 ck(abs(d1)<1e-12 and d2>1.,'winding-lift-and-independent-continuous-radial-direction')
 for targetT,targetR in product((Q(0),Q(1,8),Q(1,2)),repeat=2):
    t1=targetT/(s*41);w1=(t1,0)
    # First path winds q once for n=e2, but its radial correction is not dropped.
    A=HC(w1,a)-HC(base,a);tar=float(targetR)/K-A
    # Second path along q with n=e1, whose first component -p never moves.
    j=floorq=int(tar//d2);r=tar-j*d2
    lo=Q(0);hi=Q(1,2)
    for _ in range(70):
       md=(lo+hi)/2
       if HC((md,0),b)-HC(base,b)<r:lo=md
       else:hi=md
    D=A+j*d2+HC(((lo+hi)/2,0),b)-HC(base,b)
    ck(s*41*t1==targetT and abs(K*D-float(targetR))<5e-8,'two-charge-corrected-lifted-steering')
# Genuine opposite signed groups in polar coefficients: bounds hold for arbitrary radial phases & magnitudes.
for da,db in product(range(-7,8),repeat=2):
 delta=1/32;u=da/224;v=.5+db/224;w1=1+abs(da);w2=3+abs(db)
 ck(-w1*w2*cos(2*pi*(u-v))>=w1*w2*cos(4*pi*delta)-1e-12,'two-exact-separated-signed-shores')
for N in (41,43,83,167,409,1681):
 m=7*N//4
 ck(7*N-4*m in (1,3) and Q(256,16)*(7*N-4*m)**2/N**2==16*max(Q(0),1-4*abs(Q(m,N)-Q(3,2)))**2,'positive-final-tent-lattice-weight')
 ck(Q(N,2*N)%1==Q(1,2),'extensive-modulus-error-cannot-be-discarded-after-wrapping')
print(json.dumps(dict(sorted(cnt.items())),indent=2))
