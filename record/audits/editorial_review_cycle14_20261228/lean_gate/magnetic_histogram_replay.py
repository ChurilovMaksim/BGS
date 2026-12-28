#!/usr/bin/env python3
"""Independent exact integer replay of CAYLEY009 finite affine histogram.
This is not an analytic semicircle or BGS proof; actual Lean is separate.
"""
from collections import Counter
P=7
LETTERS=[(-1,1),(-1,4),(-1,2),(1,1),(1,4),(1,2)]
def require(x,msg):
 if not x:raise RuntimeError(msg)
def step(s,z):
 u,v,l,d=s;e,h=z
 return (h*u%P,h*(v-e)%P,(l+e*u)%P,(d+e*v-4)%P)
def state_hist(m):
 # Keep exact multiplicities, independently aggregating repeated affine states.
 hist=Counter({(1,0,0,0):1})
 for _ in range(m):
  nxt=Counter()
  for s,c in hist.items():
   for z in LETTERS:nxt[step(s,z)]+=c
  hist=nxt
 require(sum(hist.values())==len(LETTERS)**m,'affine word count')
 out=[0]*P
 for (u,v,l,d),c in hist.items():
  for x in range(P):
   if (u*x+v)%P==x:out[(l*x+d)%P]+=c
   if (-u*x+v)%P==x:out[(-l*x+d)%P]-=c
 return out
def closed(m):
 b=[-1,-1,1,0,0,1,-1];a=[1,0,0,0,0,0,0]
 for _ in range(m):a=[sum(a[j]*b[(t-j)%P] for j in range(P)) for t in range(P)]
 return [2*(x-a[6]) for x in a]
for m in range(1,5):
 h=state_hist(m);c=[x-h[6] for x in h];z=closed(m);require(c==z,f'mismatch at order {m}'); print(m,h,c)
require(state_hist(4)==[58,6,-16,-18,-18,-16,6],'fourth histogram')
print('PASS exact affine word multiplicities and independent cyclic convolution, orders 1..4')
