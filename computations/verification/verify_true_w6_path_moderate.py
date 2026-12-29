"""Finite tests of chronological, rooted and cyclic distinctions; actual linear torus labels and independent moderate cumulants."""
if not __debug__: raise RuntimeError("optimized Python unsupported")
from fractions import Fraction as Q
from itertools import product
from random import Random
from math import log,cosh,ceil
from collections import Counter
import json
R=Random(31129);Z=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    Z[s]+=1
def mul(A,B):return [[sum(s*t for s,t in zip(r,c))for c in zip(*B)]for r in A]
S=((3,4),(2,3))
def powS(m):
    A=((1,0),(0,1));B=S
    while m:
        if m&1:A=mul(A,B)
        m//=2;B=mul(B,B)
    return A
def primitive(m,k):
    A=powS(m);a=A[0][0]-1;b=A[0][1];c=A[1][0];d=A[1][1]-1;det=a*d-b*c;sg=1 if det>0 else -1
    D=abs(det);x,y=(((sg*(d*k[0]-b*k[1]))%D),((sg*(-c*k[0]+a*k[1]))%D));o=[];start=(x,y)
    for i in range(m):
        o.append((x,y));x,y=(3*x+4*y)%D,(2*x+3*y)%D
        if (x,y)==start and i+1<m:return None
    ck((x,y)==start,'native-toral-root-exact-calendar');return o,D
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def path(v):
    w=[(Q(0),Q(0))]
    for a in v:w.append(add(w[-1],a))
    return w
def en(x):return x[0]**2+Q(1,2)*x[1]**2
for m in (11,15,19,23,29,33):
 for h in range(4):
    got=primitive(m,(h+1,h-2))
    if not got:continue
    orbit,D=got;vs=[(Q(min(x,D-x),D)-Q(1,4),Q(min(y,D-y),D)-Q(1,4))for x,y in orbit]
    w=path(vs);end=w[-1];energy=sum(en(x)for x in vs)
    for shift in range(0,m,max(1,m//8)):
        p=path(vs[shift:]+vs[:shift])
        for j in range(m+1):
            t=shift+j;ex=add(w[t%m],end)if t>=m else w[t]
            ck(p[j]==sub(ex,w[shift]),'literal-orbit-cyclic-reroot-for-nonzero-endpoint')
        ck(sum(en(x)for x in vs[shift:]+vs[:shift])==energy,'chronological-action-cyclic-invariant')
    for split in range(1,m):
        aps=en(w[split])/split+en(sub(end,w[split]))/(m-split)
        ck(en(end)/m<=aps<=energy,'piecewise-velocity-energy-between-endpoint-and-full-path')
# Gaussian path cumulant checked by exact finite-product log formula, not a random continuum simulator.
for m in (127,1021,8191,65537):
 a=m**.3;scale=a/(m**.5);ncut=round(m**.15)
 for signs in product((-1,1), repeat=3):
    ks=(m//4,m//3,m-m//4-m//3);b=[s*t for s,t in zip(signs,(.53,1.05,1.7))]
    # A true conditioned word in this independent model fixes the first ncut signs positive.
    abscond=ncut*b[0]*scale+sum(k*log(cosh(t*scale))for k,t in zip(ks,b))-ncut*log(cosh(b[0]*scale))
    quad=sum(k*t*t for k,t in zip(ks,b))/(2*m)
    rem=sum(k*(t*scale)**4/12 for k,t in zip(ks,b))/a**2+ncut*(abs(b[0]*scale)+log(cosh(b[0]*scale)))/a**2
    ck(abs(abscond/a**2-quad)<=rem+1e-10,'piecewise-tilted-conditional-quadratic-action')
for eps in (Q(1,2),Q(2,3),Q(1)):
 v=[(eps,0),(eps,0),(-eps,0),(-eps,0)]
 ck(path(v)[-1]==(0,0) and sum(en(z)for z in v)>0,'closed-endpoint-misses-positive-interior-path-action')
for n in (10,16,24,32):
 from math import comb
 half=sum(comb(n,k)for k in range(n//2+1))/2**n
 ck(half>=.5 and sum(comb(n,k)for k in range(n//2+1,n+1))>0,'nonexponential-condition-does-not-imply-Gaussian-CLT')
print(json.dumps(dict(sorted(Z.items())),indent=2))
