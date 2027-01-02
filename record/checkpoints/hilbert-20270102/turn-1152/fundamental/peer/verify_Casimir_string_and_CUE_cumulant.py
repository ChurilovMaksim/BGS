"""Independent exact GT coefficient moments and finite CUE Fourier-space fourth cumulants."""
if not __debug__:raise RuntimeError('Assertions must be enabled.')
from itertools import product,combinations_with_replacement
from fractions import Fraction as F
from functools import lru_cache
from math import prod
import json
@lru_cache(None)
def dim(p):return prod(F(p[i]-p[j]+j-i,j-i) for i in range(len(p)) for j in range(i+1,len(p)))
cas=0;worst=F(10**8);strings=0
for n in range(2,8):
 for x in combinations_with_replacement(range(-5,6),n):
  if sum(x):continue
  lam=x[::-1];terms=product(*(range(lam[i+1],lam[i]+1) for i in range(n-1)));mass={}
  for mu in terms:
   a=-sum(mu);mass[a]=mass.get(a,0)+dim(mu)
  d=dim(lam);v=sum(i*i*j for i,j in mass.items())/d;C=sum(a*a+(n+1-2*(i+1))*a for i,a in enumerate(lam));assert v==F(C,n*(n+1));q=mass.get(0,0)/d;k=sum(max(0,a) for a in lam);assert q>0 and q*20000*(1+F(k,n))**3>1;cas+=1;worst=min(worst,q*(1+F(k,n))**3)
for lo in range(-18,10):
 for hi in range(lo,20):
  for m in range(1,12):
   events=sum((a*(lo+hi-a)<0 and abs(a)<=m) for a in range(lo,hi+1));assert events<=2*m*int(lo<=0<=hi);strings+=1
orders=[]
for j in range(1,5):
 for blocks in product(range(j),repeat=4):
  if set(blocks)==set(range(j)):orders.append((j,blocks))
def cum(N,row):
 z=F(0)
 for j,b in orders:
  ds=[sum(v for v,x in zip(row,b) if x==s) for s in range(j)];a=0;vis=[a]
  for e in ds:a+=e;vis.append(a)
  if not a:z+=F((-1)**(j-1),j)*max(0,N-(max(vis)-min(vis)))
 return z
pairs=0;maxnorm=0;covs=[]
for N in (3,5,8,11,17,29):
 weights={m:16*max(F(0),1-4*abs(F(m,N)-F(3,2)))**2 for m in range(N,2*N+1)};var=F(0)
 for m in range(N,2*N+1):
  for j in range(N,2*N+1):
   c4=cum(N,(m,-m,j,-j));assert abs(c4)<=75*N;pairs+=1;maxnorm=max(maxnorm,abs(c4)/N);var+=weights[m]*weights[j]*(c4+(j==m)*min(m,N)**2)
 assert var>=0;covs.append(float(var/N**3));assert var/N**3<15000
print(json.dumps(dict(exact_balanced_casimir_laws=cas,min_checked_normalized_cubic_mass=float(worst),two_coordinate_integer_string_panels=strings,exact_rank_projection_frequency_quadruples=pairs,max_fourth_cumulant_over_N=float(maxnorm),canonical_exact_N_variances=covs),sort_keys=True,indent=2))
