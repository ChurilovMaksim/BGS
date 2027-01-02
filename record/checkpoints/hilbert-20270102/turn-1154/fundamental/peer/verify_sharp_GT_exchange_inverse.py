"""Exact enumeration of the shift/component injection, including its recovered inverse."""
if not __debug__:raise RuntimeError('Assertions must be enabled.')
from itertools import product,combinations_with_replacement
from fractions import Fraction as F
from functools import lru_cache
from math import prod,log,sqrt,exp,pi,e
import json
@lru_cache(None)
def pats(p):
 if len(p)==1:return ((p,),)
 return tuple((p,*T) for q in product(*(range(p[i+1],p[i]+1) for i in range(len(p)-1))) for T in pats(q))
def flat(T):return tuple(x for row in T for x in row)
def edges(n):
 z=[];base=0
 for j in range(n,1,-1):
  for i in range(j-1):z.extend([(base+i+1,base+j+i),(base+j+i,base+i)])
  base+=j
 return z
def swap(D,E,edges):
 l=[min(a,b) for a,b in zip(D,E)];h=[max(a,b) for a,b in zip(D,E)];nn=len(D);g=[set() for _ in range(nn)]
 for u,v in edges:
  if h[u]>l[v]:g[u].add(v);g[v].add(u)
 active={nn-1};front=[nn-1]
 while front:
  i=front.pop()
  for j in g[i]-active:active.add(j);front.append(j)
 return tuple(E[i] if i in active else D[i] for i in range(nn)),tuple(D[i] if i in active else E[i] for i in range(nn))
exch=tops=0
for n in (2,3,4):
 ed=edges(n)
 for lam in combinations_with_replacement(range(-1,3),n):
  patterns=tuple(map(flat,pats(lam[::-1])));pp=set(patterns)
  for a in range(lam[0]+1,lam[-1]):
   image=set();L=[t for t in patterns if t[-1]==a-1];R=[t for t in patterns if t[-1]==a+1]
   for T,U in product(L,R):
    p,q=swap(tuple(x+1 for x in T),U,ed);A=tuple(x-1 for x in p);out=(A,q);assert A[-1]==q[-1]==a and A in pp and q in pp and out not in image;image.add(out)
    t,u=swap(tuple(x+1 for x in A),q,ed);assert tuple(x-1 for x in t)==T and u==U;exch+=1
   assert len(image)<=sum(t[-1]==a for t in patterns)**2;tops+=1
@lru_cache(None)
def dim(p):return prod(F(p[i]-p[j]+j-i,j-i) for i in range(len(p)) for j in range(i+1,len(p)))
def mass(p):
 t={};S=sum(p)
 for mu in product(*(range(p[i+1],p[i]+1) for i in range(len(p)-1))):
  a=S-sum(mu);t[a]=t.get(a,0)+dim(mu)
 return {i:x/dim(p) for i,x in t.items()}
ents=lower=0;worst=0.
for n in range(2,8):
 for sig in combinations_with_replacement(range(-4,5),n):
  if sum(sig):continue
  q=mass(sig[::-1]);H=-sum(float(x)*log(float(x)) for x in q.values());v=sum(x*i*i for i,x in q.items());k=sum(max(0,i) for i in sig);assert all(q[i]**2>=q[i+1]*q[i-1] for i in range(min(q)+1,max(q))) and float(q[0])+1e-13>=exp(-H)
  assert 3*e*(1+2*k/n)*float(q[0])>1 and 2*pi*e*(float(v)+1/12)*float(q[0])**2>=1-1e-13
  if 4*k<=7*n:assert 13*q[0]>1;worst=max(worst,float(1/q[0]))
  ents+=1
for n in range(2,10):
 for k in range(18):
  exact=mass(tuple([k]+[0]*(n-2)+[-k]))[0];assert exact==F(n-1,n-1+2*k);lower+=1
# The extremal-order witness formula is NOT a claimed universal pointwise inequality with constant one.
assert mass((1,1,-1,-1))[0]==F(2,5)<F(3,7)
print(json.dumps(dict(actual_distinct_exchange_images_and_inverses=exch,full_GT_pins_at_internal_levels=tops,dimension_weight_entropy_shape_tests=ents,exact_sharp_family_cases=lower,largest_band_inverse_in_grid=worst,adverse_to_exact_universal_constant='(1,1,-1,-1): 2/5 < 3/7'),sort_keys=True,indent=2))
