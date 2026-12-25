#!/usr/bin/env python3
"""Exact rational raw-symbol cubic trace coefficient replay; no spectral estimate."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict
# Independent complex rational pair operations.
def add(z,w):return(z[0]+w[0],z[1]+w[1])
def mul(z,w):return(z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def rmul(a,z):return (a*z[0],a*z[1])
def conv(f,g):
 h=defaultdict(Q)
 for j,x in f.items():
  for k,y in g.items():h[j+k]+=x*y
 return h
r=conv({0:Q(1),7:Q(-1,2),-7:Q(-1,2)},{0:Q(1),1:Q(1,2),-1:Q(1,2)})
# Construct raw centered f using literal product, not pre-expanded modes.
c=defaultdict(lambda:(Q(0),Q(0)))
def accumulate(u,z):c[u]=add(c[u],z)
for b in (7,-7):accumulate((0,b),(Q(1,2),Q(0)))
for b,x in r.items():
 accumulate((0,b),(x/10,Q(0)))
 for k,z in ((1,(Q(0),Q(-1,2))),(-1,(Q(0),Q(1,2)))):accumulate((0,b+k),rmul(x/100,z))
 for a,z in ((1,(Q(-3,10),Q(-2,5))),(-1,(Q(-3,10),Q(2,5)))):accumulate((a,b),rmul(x/100,z))
accumulate((0,0),(Q(-1,10),Q(0)))
c={k:v for k,v in c.items() if v!=(0,0)}
assert len(c)==32 and (0,0) not in c
h=defaultdict(lambda:(Q(0),Q(0)))
for (a,b),(e,f) in product(c,c):
 u=(-a-e,-b-f)
 if u not in c:continue
 h[a*f-b*e]=add(h[a*f-b*e],mul(mul(c[a,b],c[e,f]),c[u]))
h={k:v for k,v in h.items() if v!=(0,0)}
expected={0:Q(-273,20000),1:Q(9,800000),-1:Q(9,800000),6:Q(3,800000),-6:Q(3,800000),7:Q(-81,800000),-7:Q(-81,800000),8:Q(3,800000),-8:Q(3,800000)}
assert h=={k:(v,Q(0)) for k,v in expected.items()}
assert max(abs(b) for a,b in c)*3<41
assert max(h)-min(h)==16<41
print('Exact raw-symbol cubic trace coefficients PASS:',sorted((k,str(v[0])) for k,v in h.items()))


# Exact residue block recurrence independent of polynomial-filtration proof.
p=41
half=pow(2,-1,p)

def plus(a,b):
    n=max(len(a),len(b));return [((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0))%p for i in range(n)]
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%p
    return c
xs=[(21+j)%p for j in range(p)]
f0=[1];f1=[(-36*xs[0]**2)%p,1]
for a,b in zip(xs[:-1],xs[1:]):
    f0,f1=f1,plus(mul([(-36*b*b)%p,1],f1),[(-37*(a+half)**4*x)%p for x in f0])
f=[1]
for k in range(p):f=mul(f,[(-16-23*(k+half)**2)%p,1])
assert f1==f
from collections import Counter
m=Counter((16+23*(k+half)**2)%p for k in range(p)); assert m[16]==1 and len(m)==21 and max(m.values())==2
print('Exact 41-dimensional residue block: characteristic polynomial identity; one simple and twenty double roots PASS')
