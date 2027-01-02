"""Finite dimension-ratio/invariant lower bounds with exact GT and Weyl data."""
import math,itertools,json,sys
from fractions import Fraction
from functools import lru_cache
counts={};maxima={}
def check(label,error,tol=0.0):
 e=float(abs(error))
 if not math.isfinite(e) or e>tol:raise RuntimeError(f"{label}:{e}>{tol}")
 counts[label]=counts.get(label,0)+1; maxima[label]=max(e,maxima.get(label,0))
@lru_cache(None)
def dim(l):
 return math.prod(Fraction(l[i]-l[j]+j-i,j-i) for i in range(len(l)) for j in range(i+1,len(l)))
@lru_cache(None)
def gt(l,r):
 if len(l)==r:return {l:1}
 out={}
 for m in itertools.product(*(range(l[i+1],l[i]+1) for i in range(len(l)-1))):
  for row,c in gt(m,r).items():out[row]=out.get(row,0)+c
 return out
for n in range(3,9):
 for a in itertools.combinations_with_replacement(range(-2,3),n):
  l=tuple(reversed(a))
  for c in set(l):
   mu=tuple(x-c for x in l); z=mu.count(0); L=sum(abs(x) for x in mu)
   for r in range(1,z//2+1):
    if r>=n:continue
    cur=mu
    for j in range(r):
     inds=[i for i,x in enumerate(cur) if x==0]; k=inds[len(inds)//2]
     nxt=cur[:k]+cur[k+1:]
     drop=math.prod(1+Fraction(abs(x),abs(i-k)) for i,x in enumerate(cur) if x)
     ratio=dim(nxt)/dim(cur)
     check("exact_middle_zero_dimension_ratio",max(Fraction(0),1/drop-ratio))
     check("log_ratio_envelope",max(0,-math.log(float(ratio))-2*L/len(inds)),1e-14)
     cur=nxt
    bound=dim(cur)/dim(mu)
    # Exact SU(r) invariants directly by GT, not from deletion.
    rows=gt(l,r); q=Fraction(sum(mult for row,mult in rows.items() if len(set(row))==1),dim(l))
    check("actual_calibrated_invariant_lower_bound",max(Fraction(0),bound-q))
    if c==0:
     q0=Fraction(rows.get((0,)*r,0),dim(l))
     check("actual_uncalibrated_invariant_lower_bound",max(Fraction(0),bound-q0))
    check("aggregate_rank_exponential_budget",max(0,-math.log(float(bound))-4*r*L/z),1e-14)
# Exact exponential rank witness and factorial tail, dimension formulas vs splitting.
for n in range(3,101):
 for r in range(2,n):
  q=Fraction(math.comb(2*n-r-1,n),math.comb(2*n-1,n))
  q2=math.prod(Fraction(n-1-j,2*n-1-j) for j in range(r))
  check("sharp_symmetric_power_ratio",q-q2)
  if q>=Fraction(1,2**r):raise RuntimeError("exponential witness failed")
  counts["sharp_exponential_rank_cost"]=counts.get("sharp_exponential_rank_cost",0)+1
  if n<=7:
   l=(n-1,)+(-1,)*(n-1)
   rows=gt(l,r);actual=Fraction(sum(v for row,v in rows.items() if len(set(row))==1),dim(l))
   check("exact_witness_GT",actual-q)
if "--bad" in sys.argv:check("intentional_refusal",1)
print(json.dumps({"total":sum(counts.values()),"counts":counts,"max_error":maxima,"status":"PASS"},indent=2,sort_keys=True))
