"""Attainability and identical atomic probabilities via exact unranking on native Weyl fibres."""
if not __debug__:raise RuntimeError('optimized Python unsupported')
from itertools import product
from random import Random
from collections import Counter,defaultdict
import json
rng=Random(62091);Z=Counter()
def ck(v,s):
 if not v:raise ArithmeticError(s)
 Z[s]+=1
for n in (1,2,3):
 N=41**n;h=N//41
 for ell in (2,4,7,9):
  C=[(0,1)]
  for i in range(ell-1):a,b=C[-1];C.append(((3*a+4*b)%N,(2*a+3*b)%N))
  C=C[::-1];p=defaultdict(list)
  for e in product((0,1),repeat=ell):
   v=tuple(sum(z*d[k] for z,d in zip(e,C))%h for k in range(2));p[v].append(e)
  memo={}
  def go(i,v):
   key=(i,v)
   if key not in memo:
    if i==ell:memo[key]=int(v==(0,0))
    else:memo[key]=go(i+1,v)+go(i+1,tuple((x-y)%h for x,y in zip(v,C[i])))
   return memo[key]
  for v,S in p.items():
   r=go(0,v);ck(len(S)==r,'exact-reachable-probability-denominator')
   for k in range(r):
    s=k;y=v;o=[]
    for i,di in enumerate(C):
     n0=go(i+1,y);b=(s>=n0);o.append(int(b))
     if b:s-=n0;y=tuple((a-t)%h for a,t in zip(y,di))
    ck(tuple(o)==S[k] and s==0,'conditional-bit-unranking-is-measure-preserving')
   x0=(v[0]+h*rng.randrange(41))%N;y0=(v[1]+h*rng.randrange(41))%N
   e=S[rng.randrange(r)];target=(x0,y0);pre=[rng.randrange(41) for i in range(ell-2)]
   residual=tuple((target[k]-sum(c[k]*a for c,a in zip(C,e))-h*sum(c[k]*a for c,a in zip(C,pre)))%N for k in range(2))
   u,w=(x//h for x in residual);sol=[(a,b)for a in range(41)for b in range(41)if (4*a-u)%41==0 and (3*a+b-w)%41==0]
   ck(len(sol)==1,'native-last-two-lifts-unique-all-conditional-seeds')
  for _ in range(5):
   v=(rng.randrange(h),rng.randrange(h));ck(go(0,v)==len(p[v]),'zero-mass-target-declared-unreachable')
print(json.dumps(dict(Z),indent=2))
