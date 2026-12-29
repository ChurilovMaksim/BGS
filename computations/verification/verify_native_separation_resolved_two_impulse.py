#!/usr/bin/env python3
"""Exact long-cycle oracle, marked root-of-unity physical scalar, and critical product controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__: raise SystemExit('REFUSED: assertions disabled')
from itertools import permutations
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import prod,cosh,sinh,exp,expm1,sqrt,log,ceil
from decimal import Decimal as E, localcontext
import json

def cyc(p):
 c=[-1]*len(p);j=0
 for i in range(len(p)):
  if c[i]>=0:continue
  while c[i]<0:c[i]=j;i=p[i]
  j+=1
 return c,j

def tr_root4(v,d):
 p=[0]*4
 for s in v:p[s*d%4]+=1
 return (p[0]-p[2],p[1]-p[3])
def ctimes(z,v):return (z[0]*v[0]-z[1]*v[1],z[0]*v[1]+z[1]*v[0])

def check():
 checks=Counter(); dist_probes=Counter(); near=[]
 for k in range(2,9):
  raw=Counter(); split=defaultdict(Counter)
  for cut in permutations(range(1,k)):
   tau=[0]*k;cs=(0,)+cut
   for i,x in enumerate(cs):tau[x]=cs[(i+1)%k]
   pi=[(a-1)%k for a in tau];labs,b=cyc(pi);raw[b]+=1
   for u in range(1,k):
    joined=labs[0]==labs[u];split[u][(b,joined)]+=1
    p2=[u if a==0 else 0 if a==u else a for a in pi];assert cyc(p2)[1]==b+(1 if joined else -1)
    checks['explicit_transposition_splits_or_joins']+=1
   checks['long_orders']+=1
  for n in (2,3,7,9):
   w=[prod(n-j+r for r in range(k)) for j in range(k)];t=sum(w);F0=sum(n**i*v for i,v in raw.items());assert t==k*F0
   P0=[]
   for u in range(1,k):
    S=sum((1-int(j>=u)-int(j>=k-u))*w[j] for j in range(k));R=F(S,t);P=(n*R-1)/(n*n-1);B=[prod(n-j+r for r in range(k+1)) for j in (0,k,u,k-u)]
    assert R==F(B[0]+B[1]-B[2]-B[3],B[0]-B[1]);assert 0<=P<1
    c=split[u];n0=sum(v*n**b for (b,joined),v in c.items() if joined);assert P==F(n0,F0);P0.append(P)
    checks['exact_weighted_marked_probabilities']+=1
    for z in [(0,)*n,tuple((2*i+1)%4 for i in range(n)),tuple((i+i//2)%4 for i in range(n))]:
     for m in (-3,-1,0,2,5):
      p=tr_root4(z,m);pr=p[0]**2+p[1]**2;q=F(pr,n*n);J=F(sum((v*n**b if joined else 0) for (b,joined),v in c.items()),F0)+F(sum(v*n**b*pr for (b,joined),v in c.items() if not joined),F0*n*n)
      assert J==P+(1-P)*q;assert 0<=J-q<=P
      if P and q==1:assert n*(J-q)==0 and n*P!=0;checks['unconditional_intercept_counterexamples']+=1
      checks['exact_signed_impulse_scalars']+=1
   assert P0==P0[::-1]
   if len(set(P0))>1:checks['distance_average_is_not_pointwise_controls']+=1
 # Decimal recurrence w_(j+1)/w_j=(N-j-1)/(N+k-j-1) avoids huge factorials.
 # Uniform sup against fixed x=k²/(2N), adjacency relative and independent uniform average.
 with localcontext() as ctx:
  ctx.prec=55
  for s in (1,2,3):
   for m in (37,101,307,997):
    n=m*m;k=s*m;x=E(k*k)/(2*n);w=[E(1)]
    for j in range(k-1):w.append(w[-1]*E(n-j-1)/E(n+k-j-1))
    wp=[E(0)];
    for a in w:wp.append(wp[-1]+a)
    den=wp[-1];ex=x.exp();mx=(-x).exp();sx=(ex-mx)/2;cx=(ex+mx)/2
    avg=E(0);err=E(0)
    for u in range(1,k):
     R=(wp[u]+wp[k-u]-den)/den;NP=n*(n*R-1)/(n*n-1);v=E(u)/k;y=x*(1-2*v);K=(cx-(y.exp()+(-y).exp())/2)/sx
     err=max(err,abs(NP-K));avg+=NP
     if u==1:assert abs(NP*k/(2*x)-1)<E(7)/m;near.append(float(NP*k/(2*x)))
     checks['high_precision_separation_distances']+=1
    assert err<E(2)/m;assert abs(avg/(k-1)-(cx/sx-1/x))<E(2)/m
    checks['independent_uniform_critical_profiles']+=1
 print(json.dumps({'status':'PASS','counters':dict(checks),'min_max_finite_adjacent_scaling_ratio':[min(near),max(near)],'scope':'finite checks; no physical asymptotic or BGS status inferred'},sort_keys=True,indent=2))
if __name__=='__main__':check()
