#!/usr/bin/env python3
"""Independent exact finite critical-quantization, winding and primitive-excursion controls."""
if not __debug__: raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as Q
from itertools import product
from math import sqrt,sin,cos,pi,floor
from collections import Counter
import json
cnt=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    cnt[s]+=1
# Exact affine cube slices. Cross-product null elimination does not assume general position.
def clamp(z,xx):
 x=list(map(Q,xx)); n=len(x); tgt=tuple(sum(a[t]*h for a,h in zip(z,x))for t in range(2))
 def det(a,b):return a[0]*b[1]-a[1]*b[0]
 while True:
    ff=[j for j in range(n)if -1<x[j]<1]
    if len(ff)<3:break
    j,k,l=ff[:3];a,b,c=z[j],z[k],z[l];ds=[det(b,c),det(c,a),det(a,b)]
    if not any(ds):
        t=0 if a[0] or b[0] else 1
        ds=[b[t],-a[t],0]
        if not any(ds):ds=[1,0,0]
    ck(all(sum(v[t]*s for v,s in zip((a,b,c),ds))==0 for t in (0,1)),'exact-cube-kernel')
    h=min((1-x[i])/s if s>0 else (-1-x[i])/s for i,s in zip((j,k,l),ds)if s)
    for i,s in zip((j,k,l),ds):x[i]+=h*s
    ck(all(-1<=v<=1 for v in x),'cube-boundary-preserved')
 ck(tuple(sum(a[t]*h for a,h in zip(z,x))for t in range(2))==tgt,'same-complex-target-after-extremizing')
 y=[1 if h>=0 else -1 for h in x];err=[sum(a[t]*h for a,h in zip(z,y))-tgt[t]for t in range(2)]
 ck(sum(w*w for w in err)<=4*max(u*u+v*v for u,v in z),'round-two-last-binary-digits')
for n in (3,7,13,22):
 for seed in range(31):
    z=[((j*j+seed*j+4)%11-5,(2*j*j+j+3*seed)%15-7) for j in range(n)]
    if not seed%4:z=[(u,2*u)for u,v in z]
    clamp(z,[Q((seed+3*j)%15-7,7)for j in range(n)])
for d in range(1,270):
    kd=(d+4)//4
    for n in range(1,75):
        ck((d<4*n)==(n>=kd),'exact-every-level-protected-cutoff')
        if n>=kd:
            ck(all((41**n *a)%(41**kd)==0 for a in range(-9,10)),'common-last-digits-clear')
for n in range(1,60):
    N=41**n;M=N*41
    ck(7*N<5*M,'infinite-bands-disjoint')
# Actual native hyperbolic linear matrix. Exact (L^D-I)^-1 w builds a single periodized homoclinic excursion.
L=(3,-4,-2,3)
def mul(A,B):
 a,b,c,d=A;e,f,g,h=B;return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def power(m):
 a=(1,0,0,1);b=L
 while m:
    if m%2:a=mul(a,b)
    b=mul(b,b);m//=2
 return a
def step(x):return ((3*x[0]-4*x[1])%1,(-2*x[0]+3*x[1])%1)
def true_orbit(x):
 a=[x];y=step(x)
 while y!=x:a.append(y);y=step(y)
 return a
def potential(x):
    a,b=x;return a*(1-a)+b*(1-b)+a*(1-a)*b*(1-b)
def g(x):
 a,b=map(float,x);return .37+cos(2*pi*a)+.3*sin(2*pi*b)-.2*cos(2*pi*(2*a-b))
for x in ((Q(0),Q(0)),(Q(1,3),Q(0)),(Q(1,5),Q(0)),(Q(1,4),Q(1,4))):
 base=true_orbit(x);d=len(base);s=sum(map(g,base));offsets=[]
 for k in (8,9,10,13,17,18,19,24):
    D=k*d;a,b,c,e=power(D);det=(a-1)*(e-1)-b*c
    p=((x[0]+Q(e-1,det))%1,(x[1]-Q(c,det))%1)
    orb=true_orbit(p)
    ck(len(orb)==D,'native-toral-excursion-genuine-primitive')
    ck(sum(Q(1,3)+potential(step(z))-potential(z)for z in orb)==Q(D,3),'exact-real-coboundary-rotation')
    offsets.append(sum(map(g,orb))-k*s)
 ck(max(offsets[-4:])-min(offsets[-4:])<2e-6,'single-excursion-asymptotic-common-real-offset')
for D in range(10,280):
 for e in range(1,D):
    if D%e:continue
    for K in (0,1,(D-1)//4):
       if 4*K>=D:continue
       w=(K//e+1)*e
       ck(K<w<D-K,'proper-period-coset-cannot-fit-excursion-marker')
for b in range(1,25):
 roots={Q(k,b)%1 for k in range(137,137+b)}
 far=max(2*abs(sin(pi*float(z)))for z in roots)
 expected=0 if b==1 else (2 if not b%2 else 2*cos(pi/(2*b)))
 ck(abs(far-expected)<1e-12 and (b==1 or far>=sqrt(3)-1e-12),'exact-finite-rotation-sharp-gap')
for start,length in ((10**3,300),(99999,600),(378221,1000)):
 v=sorted(((start+j)*sqrt(2))%1 for j in range(length));gaps=[b-a for a,b in zip(v,v[1:])]+[1+v[0]-v[-1]]
 ck(max(gaps)<.007,'late-irrational-consecutive-window-net')
# Winding obstruction: every nonzero small winding vector survives L^T-I; robust to sign of native kernel.
for a,b in product(range(-19,20),repeat=2):
 ck( ((2*a-2*b,-4*a+2*b)==(0,0)) == (a==b==0),'native-winding-no-fixed-vector')
# Repeated-only controls: a nonzero constant 1/3 is invisible to multiples of 3; growing interval length is material.
ck(Q(9,3).denominator==1 and Q(10,3).denominator!=1,'thin-noninterval-canonical-negative')
print(json.dumps(dict(sorted(cnt.items())),indent=2))
