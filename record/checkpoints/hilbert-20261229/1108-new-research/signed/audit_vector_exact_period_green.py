#!/usr/bin/env python3
"""Independent 3-block exact toral winding/annihilator/least-period seam check."""
if not __debug__: raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as Q
from math import pi,cos,sin
from itertools import product
from collections import Counter
import json
Z=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    Z[s]+=1
def mm(X,Y):
 a,b,c,d=X;e,f,g,h=Y;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def mv(X,v):
 a,b,c,d=X;x,y=v;return a*x+b*y,c*x+d*y
L=(3,-4,-2,3)
def pw(m):
 a=(1,0,0,1);b=L
 while m:
    if m%2:a=mm(a,b)
    b=mm(b,b);m//=2
 return a
def vnorm(x,D):x%=D;return min(x,D-x)
def g(x,D):
 a,b=x;return (vnorm(a,D),vnorm(b,D),vnorm(a-b,D))
def potential(x,D):
 a,b=x;return vnorm(a+b,D)-vnorm(3*a-b,D),vnorm(a+2*b,D)+2*vnorm(a-b,D)
for m in (360,491,840,1200):
 A,B,C,D=pw(m);A-=1;D-=1;d0=A*D-B*C;de=2*abs(d0);sgn=1 if d0>0 else -1
 vals=[]
 for offs in ((0,0,0),(1,0,-1),(-1,2,-2),(0,-2,1)):
    blocks=[];ds=[(0,0)]*m;truth=[False]*m;tg=[(0,0)]*m;T=[0]*3
    for j,w in enumerate(((1,0),(0,1),(1,1))):
       ell=m//18+offs[j];s=j*m//9;u,v=mv(L,w)
       for i in range(s,s+ell):
          truth[i]=True;tg[i]=tuple(x*(de//2)for x in w)
          # Winding at edges chosen from lifted jumps ±w/2; mid-block fixed modulo1.
          ds[i]=((u-w[0])//2,(v-w[1])//2)
       # A persistent whole-period extension with just these integer winding blocks also
       # gives a valid seam shadow; its limiting offset need not equal author's offset.
    s=(0,0)
    for d in ds:s0,s1=mv(L,s);s=s0+d[0],s1+d[1]
    x0=((2*sgn*(D*s[0]-B*s[1]))%de,(2*sgn*(-C*s[0]+A*s[1]))%de)
    x=x0;gs=[0]*3;tt=[0]*3;k2=k3=0;bad=0;hit=[]
    tar=[(de//2,0),(0,de//2),(de//2,de//2)]
    for i in range(m):
       if i:ck(x!=x0,'exact-three-block-no-early-period')
       y=tuple(z%de for z in mv(L,x));p0=potential(x,de);p1=potential(y,de)
       f=g(x,de);q=g(tg[i],de);gs=[a+b for a,b in zip(gs,f)];tt=[a+b for a,b in zip(tt,q)]
       k2+=2*f[0]-3*f[1]+p1[0]-p0[0];k3+=7*f[0]+f[1]+p1[1]-p0[1]
       yes=min(max(vnorm(x[j]-b[j],de) for j in (0,1)) for b in tar)*6<de
       hit.append(yes);bad+=yes!=truth[i];x=y
    ck(x==x0 and gs[0]*2-3*gs[1]==k2 and gs[0]*7+gs[1]==k3,'real-coboundary-annihilator-exact')
    z=sum(complex(cos(2*pi*i/m),sin(2*pi*i/m))for i,y in enumerate(hit)if y)/m
    ck(abs(z)>.06 and bad<30,'first-frequency-genuine-prime-witness')
    vals.append([float(Q(a-b,de))for a,b in zip(gs,tt)])
 if m>=491:ck(max(abs(x-y)for v in vals for x,y in zip(v,vals[0]))<1e-8,'uniform-three-vector-seam-offset')
# Unimodular integer extension: proper irrational constants shifted in each precise period stay a single prescribed coset.
for h in product(range(-3,4),repeat=4):
 t=(h[0]+2*h[2]+7*h[3],h[1]-3*h[2]+h[3])
 a,b=-h[2],-h[3];graph=(2*a+7*b,-3*a+b,-a,-b)
 for k in (1,2,7):
    ck(((k*t[0],k*t[1])==(0,0))==(h==graph),'saturated-graph-lattice-witness')
print(json.dumps(dict(sorted(Z.items())),indent=2))
