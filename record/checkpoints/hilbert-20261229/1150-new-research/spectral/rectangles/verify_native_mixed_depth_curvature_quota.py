#!/usr/bin/env python3
"""Exact Laurent-series models with correlated genuine-shape Tate errors vs pointwise counterexample."""
if not __debug__: raise RuntimeError('optimized Python disables verification')
import math,random,json,itertools
from fractions import Fraction as F
rng=random.Random(4100679);p=41
# F_41[w]/(w²-27), sparse Laurent-polynomial uniformizer T; integer exponents can cover distant levels exactly.
def qa(x,y):return (x%p+y%p)%p+p*((x//p+y//p)%p)
def qm(x,y):return (x%p*(y%p)+27*(x//p)*(y//p))%p+p*((x%p*(y//p)+(x//p)*(y%p))%p)
def add(*ls):
 h={}
 for a in ls:
  for k,v in a.items():h[k]=qa(h.get(k,0),v)
 return {k:v for k,v in h.items() if v}
def prod(x,y):
 o={}
 for a,aa in x.items():
  for b,bb in y.items():o[a+b]=qa(o.get(a+b,0),qm(aa,bb))
 return {k:v for k,v in o.items() if v}
def sc(x,s,e=0):return {k+e:qm(v,s) for k,v in x.items() if qm(v,s)}
def err(Q,c,U):
 # Four analytic terms with worst permissible Gauss valuation exactly 3Q−32 on v(U)≥Q−1.
 v={0:1};r={}
 for k in range(4):r=add(r,sc(v,c[k],3*Q-32-k*(Q-1)));v=prod(v,U)
 return r
rect=earlier=nonpoint=0;minmargin=None;truepoint=0
for n in range(3,10):
 for i,j in itertools.combinations(range(1,n),2):
  A,B=p**i,p**j;X={A-1:rng.randrange(1,p),A+2:rng.randrange(1,p)};Y={B-1:rng.randrange(1,p),B+1:rng.randrange(1,p)};r=add(X,Y,sc(prod(X,Y),1,1))
  for s in range(8):
   m=15-s;c=rng.choice((1,27,41,9*41)); coeff=[rng.randrange(1,p*p) for _ in range(3)];f=lambda u:add({0:7},sc(u,coeff[0],m),sc(prod(u,u),c,-s),sc(prod(prod(u,u),u),coeff[1],-s-7))
   v={(0,0):f({}),(1,0):f(X),(0,1):f(Y),(1,1):f(r)};expected=A+B-2-s;lead=qm(qm(X[A-1],Y[B-1]),qm(2,c))
   bare=add(v[1,1],sc(v[1,0],40),sc(v[0,1],40),v[0,0]);assert min(bare)==expected and bare[expected]==lead
   for a in (0,1):
    for t in range(i,j):
     Q=p**t;v0=[rng.randrange(1,p*p) for _ in range(4)];e0=err(Q,v0,{});e1=err(Q,v0,Y);assert min(add(e1,sc(e0,40)))>=B-1+2*Q-31;v[a,0]=add(v[a,0],e0);v[a,1]=add(v[a,1],e1);earlier+=1
   for a,b in v:
    for t in range(j,n):
     Q=p**t;v[a,b]=add(v[a,b],{3*Q-32:rng.randrange(1,p*p)});truepoint+=1
   obs=add(v[1,1],sc(v[1,0],40),sc(v[0,1],40),v[0,0]);assert min(obs)==expected and obs[expected]==lead;rect+=1
   evil=add(bare,{3*A-32:1});assert min(evil)<expected;nonpoint+=1
   margin=(B-1+2*A-31)-expected;minmargin=margin if minmargin is None else min(minmargin,margin)
# The all-argument divided-difference identity over rationals, with no asymptotic or arithmetic-slope shortcuts.
checks=0
def dif(f,z):return f(z[0]) if len(z)==1 else (dif(f,z[1:])-dif(f,z[:-1]))/(z[-1]-z[0])
for eta,x,y in itertools.product((F(1,3),F(-2,7),F(2)),(F(1,7),F(-2,9),F(3,5)),(F(4,7),F(1,5),F(-7,3))):
 r=x+y+eta*x*y
 if len({F(0),x,y,r})<4:continue
 for k in range(1,12):
  f=lambda v:v**k-3*v**(k+1)+7;assert f(r)-f(x)-f(y)+f(0)==x*y*(dif(f,(F(0),x,r))+(1+eta*y)*dif(f,(F(0),y,r))+eta*dif(f,(x,r)));checks+=1
# All fractions across levels and true initial residue multiplicities from the analytic table.
sSet=(1,3,5,6);mSet=(9,10,12,14);seen=set();quota=depthPairs=0
for n in range(1,31):
 d=40*41**(n-1);V=[(2,1)]+[(s+2,1+(s in sSet)) for s in range(1,8)];V += [(41**i+m+1,1+(m in mSet)) for i in range(1,n) for m in range(8,16)];V +=[(41**i+41**j-s,1+(s in sSet)) for i in range(1,n) for j in range(i,n) for s in range(1,8)]
 assert len({q for q,w in V})==len(V) and sum(w for q,w in V)==23*n-11+11*math.comb(n-1,2)
 for q,w in V:
  v=F(q,d);assert 0<v<1 and q%41 and v not in seen;seen.add(v)
 quota+=sum(w for q,w in V);depthPairs+=math.comb(n-1,2)
print(json.dumps(dict(status='PASS',sparse_exact_unramified_mixed_rectangles=rect,correlated_analytic_error_differences=earlier,late_genuine_shape_pointwise_errors=truepoint,failed_uncorrelated_pointwise_countermodels=nonpoint,earlier_join_margin_min=minmargin,rational_divided_difference_identities=checks,independent_graded_forms=quota,all_distinct_fractions=len(seen),different_depth_pairs=depthPairs),sort_keys=True))
