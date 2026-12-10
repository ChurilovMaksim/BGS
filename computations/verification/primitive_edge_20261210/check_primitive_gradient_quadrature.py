#!/usr/bin/env python3
"""Independent real-space 12-edge variance diagnostic; not a quantum trace."""
import math
from itertools import product
import numpy as np
P,R,slope=65537,12,203
def T(a,b):return 3*a+2*b,4*a+3*b
def Ti(a,b):return 3*a-2*b,-4*a+3*b
possible=set()
for k,l in product(range(-9,10),range(-1,2)):
    a,b=k,l;c,d=Ti(k,l)
    for _ in range(R):
        possible.add((a,b));possible.add((c,d));a,b=T(a,b);c,d=Ti(c,d)
if len(possible)!=1299 or len({(a+slope*b)%P for a,b in possible})!=len(possible):
    raise ArithmeticError("rank-one quadrature aliases a quadratic cross term")
j=np.arange(P,dtype=np.int64)
sn=np.sin(2*np.pi*j/P);cs=np.cos(2*np.pi*j/P);r2=math.sqrt(2);li=3-2*r2
def grad(a,b):
    # Direct differentiation of g(q,p), not its assembled Fourier coefficients.
    c,s=cs[a],sn[a];C,S=cs[(7*a)%P],sn[(7*a)%P]
    r=(1-C)*(1+c);rs=(1+C)*(1-c)
    rq=7*S*(1+c)-(1-C)*s;rsq=-7*S*(1-c)+(1+C)*s
    co=(-3*cs[b]+4*sn[b])/5;si=(-3*sn[b]-4*cs[b])/5
    return 2*np.pi*(-7*S+rq/10+(rq*s+r*c)/100+rsq*co/100),-2*np.pi*rs*si/100
a,b=j,(slope*j)%P;c,d=(3*a-4*b)%P,(-2*a+3*b)%P
f=np.zeros(P)
for t in range(R):
    dx,dy=grad(a,b);ex,ey=grad(c,d)
    f+=li**t*(dx/2-dy/(2*r2)-li*(ex/2+ey/(2*r2)))
    a,b=(3*a+4*b)%P,(2*a+3*b)%P;c,d=(3*c-4*d)%P,(-2*c+3*d)%P
v=np.pi**2*(7/500000+r2*29967903/2000000)
if abs(np.mean(f))>1e-12 or abs(np.mean(f*f)-v)>1e-10:
    raise ArithmeticError("quadrature comparison failed")
print(dict(points=P,slope=slope,exactly_separated_frequencies=len(possible),
           truncation=R,mean=float(f.mean()),variance=float(np.mean(f*f)),formula=v,
           abs_diff=abs(float(np.mean(f*f))-v),numpy=np.__version__))
