#!/usr/bin/env python3
"""Independent exact native weighted conductor-one maximal orbit and generator arithmetic.
No numerical Heisenberg matrix calculation is used."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import factorial
p=41
def mv(v):return (3*v[0]+2*v[1],4*v[0]+3*v[1])
def source():
 R={0:4,1:2,-1:2,7:-2,-7:-2,6:-1,-6:-1,8:-1,-8:-1}
 g={}
 for b in range(-9,10):
  for l in [-1,0,1]:
   if l==0:
    a=2000*int(abs(b)==7)+100*R.get(b,0)-400*int(b==0)
    d=5*(R.get(b+1,0)-R.get(b-1,0))
   else:
    s=-1 if b%2 else 1
    a=-3*s*R.get(b,0);d=-4*l*s*R.get(b,0)
   if a or d:g[b,l]=(a,d)
 assert len(g)==32
 H={v:a*a+d*d for v,(a,d) in g.items()}
 pairs=[]
 for u in g:
  v=mv(u)
  if v in g:
   a,d=g[u];b,e=g[v]
   H[v]+=2*(a*b+d*e);pairs.append((u,v))
 assert set(pairs)=={((1,-1),(1,1)),((-1,1),(-1,-1))}
 assert min(H.values())>0 and sum(H.values())==6603188
 assert all((v[0]+12*v[1])%p and (v[0]-12*v[1])%p for v in H)
 return H,pairs
def acos_bounds(x):
 t=sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(24))
 return t,t+x**49/49
def trig():
 a,b=acos_bounds(F(1,5));c,d=acos_bounds(F(1,239))
 plo,phi=F(314159265358979,10**14),F(314159265358980,10**14)
 assert 16*a-4*d>plo and 16*b-4*c<phi
 lo=[];hi=[]
 for r in range(21):
  x=F(2*r,p)
  hi.append(sum((-1)**i*(x*(phi if i%2==0 else plo))**(2*i)/factorial(2*i) for i in range(9)))
  lo.append(sum((-1)**i*(x*(plo if i%2==0 else phi))**(2*i)/factorial(2*i) for i in range(8)))
 return lo,hi
def orbit(v):
 o=[]
 for _ in range(5):
  o.append(tuple(x%p for x in v));v=mv(v)
 assert tuple(x%p for x in v)==o[0]
 return o
def hist(H,a):
 C=Counter()
 for v,w in H.items():
  for x,y in orbit(v):
   d=(x*a[1]-y*a[0])%p;C[min(d,p-d)]+=w
 return tuple(C[d] for d in range(21))
def maximize():
 H,pairs=source();lo,hi=trig();x=(19,0);S=5*sum(H.values())
 want=(6601788,13000800,0,0,200,203600,13121800,40400,0,100,976,41000,400,100,0,400,1800,400,100,1976,100)
 target=hist(H,x);assert target==want and sum(target)==S
 orb=set(orbit(x)+orbit(tuple((-u)%p for u in x)));assert len(orb)==10
 lo_star=sum(b*c for b,c in zip(lo,target))/S;hi_star=sum(b*c for b,c in zip(hi,target))/S
 assert lo_star>F(8348,10000) and hi_star<F(8349,10000)
 others=[]
 for a in product(range(p),repeat=2):
  if a==(0,0):continue
  C=hist(H,a)
  if a in orb:assert C==target
  else:others.append((sum(b*c for b,c in zip(hi,C))/S,a))
 maxother,arg=max(others);assert maxother<F(786,1000)<lo_star
 sig=F(1650797,4000000)
 gaplo=sig*(1-hi_star);gaphi=sig*(1-lo_star)
 assert gaplo>F(68171,10**6) and gaphi<F(68172,10**6)
 return target,len(orb),len(others),float(lo_star),float(hi_star),float(maxother),arg,float(gaplo),float(gaphi)
if __name__=="__main__":print("exact native weighted orbit and all finite comparisons:",maximize())

