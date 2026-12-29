#!/usr/bin/env python3
"""Finite exact controls for the native ordinal orbit partition (no spectral asymptotic)."""
if not __debug__:
    raise RuntimeError('optimized Python is unsupported; run without -O')
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, permutations
from math import comb, factorial, prod
import json
counts=Counter()
def ck(ok,key):
    if not ok: raise ArithmeticError(key)
    counts[key]+=1
# No arbitrarily assigned proper repeat is allowed to be a double at another owner clock.
for N in range(3,63,2):
 for d in range(1,2*N):
  ms=[m for m in range(N+1,2*N) if m%d==0];own=[m for m in ms if m==d or m==2*d]
  ck(len(own)<=1 and all(3*d<=m for m in set(ms)-set(own)),'owner-and-third-repeat')
# Exhaust unweighted and unequal inputs/ordering; all cyclic sector endpoints are eligible.
for k in (2,3,4):
 for n in range(1,6):
  for v in product((1,2,4),repeat=n):
   t=max(v);load=[0]*k;prefix=[[0]*k];cols=[]
   for h in v:
    j=min(range(k),key=lambda j:(load[j],j));cols.append(j);load[j]+=h
    ck(max(load)-min(load)<=t,'least-load-prefix');prefix.append(load[:])
   for j in range(k):
    D=[k*r[j]-sum(r) for r in prefix]
    ck(all(abs(D[t1]-D[t0])<=2*k*t for t1 in range(n+1) for t0 in range(t1+1)),'every-argument-sector')
    f=[(-1 if i%2 else 1)*(1+i%3) for i in range(n)]
    lhs=sum((k*(c==j)-1)*h*g for c,h,g in zip(cols,v,f));rhs=D[-1]*f[-1]+sum(D[i+1]*(f[i]-f[i+1]) for i in range(n-1));ck(lhs==rhs and abs(lhs)<=k*t*(abs(f[-1])+sum(abs(f[i]-f[i+1]) for i in range(n-1))),'signed-Abel-with-prefix-bound')
# Separate fine bins / squares, including adversarial unequal owner weights in the same angular order.
for k in (2,3,5,7):
 for q in (F(1,2),F(2,3),F(4,5)):
  for cutoff in (2,3,5):
   bcol=[F(0)]*k; acol=[F(0)]*k; btot=atot=F();errs=F();t=F(12)
   for i in range(cutoff):
    vals=[t*(q+(1-q)*F(1+j,10)) for j in (3,1,7,9,2,4,0,8,2,6)];bs=[F(0)]*k;aa=[F(0)]*k
    for v in vals:
     j=min(range(k),key=lambda j:(bs[j],j));bs[j]+=v;aa[j]+=v*v
    T=sum(aa);B=sum(bs)
    for j in range(k):ck(abs(aa[j]-T/k)<=(1/q-1)*T/k+t*t,'weighted-bin-square-discrepancy')
    for j in range(k):bcol[j]+=bs[j];acol[j]+=aa[j]
    atot+=T;btot+=B;errs+=t*t;t*=q
   ck(all(abs(a-atot/k)<=(1/q-1)*atot/k+errs for a in acol),'summed-square-bins')
# Exact integer complex roots of unity; interpolate no phases, no branch approximation.
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def add(a,b):return a[0]+b[0],a[1]+b[1]
def norm(a):return sum(u*u for u in a)
def conj(a):return a[0],-a[1]
def powr(z,r):
 a=(1,0)
 for _ in range(r):a=mul(a,z)
 return a
def factmult(n):return factorial(sum(n))//prod(factorial(i) for i in n)
ph=((1,0),(0,1),(-1,0),(0,-1))
for k in (2,3):
 for extra in (False,True):
  z=[];color=[];load=[0]*k
  for a in range(4):
   for u in range(k+(extra and a==0)):
    j=min(range(k),key=lambda j:(load[j],j));color.append(j);load[j]+=1;z.append(ph[a])
  n=len(z);S=[(sum(z[i][0] for i in range(n) if color[i]==j),sum(z[i][1] for i in range(n) if color[i]==j)) for j in range(k)]
  for r in (1,2,3):
   profile=defaultdict(lambda:(0,0));hard=Counter();absolute=Counter();tlist=[]
   for X in product(range(n),repeat=r):
    h=tuple(sum(color[i]==j for i in X) for j in range(k));inds=tuple(sorted(X));a=(1,0)
    for i in X:a=mul(a,z[i])
    tlist.append((h,inds,a));profile[h]=add(profile[h],a);hard[(h,inds)]+=1;absolute[h]+=1
   # Direct arrays if r<=2; grouping by two independent catalogs for order 3.
   signed_obs=Counter();hard_obs=Counter()
   if r<=2:
    for h,idx,a in tlist:
     for v,idv,b in tlist:
      if v!=h:continue
      w=mul(a,conj(b));signed_obs[(h,0)]+=w[0];signed_obs[(h,1)]+=w[1]
      if idx==idv:hard_obs[h]+=w[0]
   M=Counter()
   for (h,idx),v in hard.items():M[h]+=v*v
   for h,acc in profile.items():
    val=factmult(h)**2*prod(norm(S[j])**nj for j,nj in enumerate(h));ck(val==norm(acc),'exact-coherent-color-profile')
    if r<=2:ck(signed_obs[(h,0)]==val and signed_obs[(h,1)]==0 and hard_obs[h]==M[h],'unweighted-complex-all-pairs')
    # Direct, independent restricted weighted orbit occupancy enumerator in each color.
    loc=[]
    for j,nj in enumerate(h):
     C=[i for i in range(n) if color[i]==j];cnt=Counter(tuple(sorted(x)) for x in product(C,repeat=nj));loc.append(sum(v*v for v in cnt.values()))
    ck(M[h]==factmult(h)**2*prod(loc),'once-counted-per-profile-with-repeats')
    if not extra:ck(val==0 and M[h]>0,'negative-saturation-in-every-profile-including-repeats')
   prob=F(sum(v*v for v in absolute.values()),n**(2*r));p=[F(i,n) for i in load];u=sum(v*v for v in p);top=factorial(r)*u**r
   ck(top*(1-comb(r,2)*max(x*x for x in p)/u)<=prob<=top,'raw-exposure-once-counted-bounds')
# Exact same global sum and moduli but opposite sign for any fixed assigned balanced coloring.
for K in (2,4,6,8):
 for H in (2,4,8):
  z1=[-H if j<K//2 else H for j in range(K)];z2=[0]*K
  ck(sum(z1)==sum(z2)==0 and sum(v*v-H for v in z1)>0>sum(v*v-H for v in z2),'phase-blind-partition-negative-control')
print(json.dumps(dict(sorted(counts.items())),indent=2))
