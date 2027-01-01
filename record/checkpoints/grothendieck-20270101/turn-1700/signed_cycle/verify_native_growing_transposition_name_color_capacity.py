#!/usr/bin/env python3
"""Exact hook/Beta controls and rate-only analytic capacity replay, not native dynamics."""
from fractions import Fraction as Q
from math import comb, factorial, ceil, log, exp, log1p
from itertools import permutations
import json

def require(t):
 if not t: raise AssertionError('exact growing-color control failed')
counts={'hook_exact':0,'hook_odd_adverse':0,'duration_factor_exact':0,'cycle_permutation_exact':0,'capacity_rates':0,'name_color_count':0}
for r in range(1,151):
 k=2*r
 coeff=[sum((-1)**i*comb(r,i)*comb(r-1,j-i) for i in range(max(0,j-r+1),min(r,j)+1)) for j in range(k)]
 result=sum((Q(c,comb(k-1,j)) for j,c in enumerate(coeff)),Q(0))
 expected=Q(k,r+1) if r%2==0 else Q(0)
 require(result==expected);counts['hook_exact']+=1
 if r%2: require(result==0);counts['hook_odd_adverse']+=1
 if r%2==0:
  # algebra of duration composition, labeled relative count and compatible upper count
  upper=Q(factorial(k-1),r+1)
  require(upper.denominator==1)
  for d,t in [(1,k+7),(3,3*k+6),(11,11*k+2)]:
   comp=comb(t-k*d+k-1,k-1)
   left=Q(factorial(k),2**r)*upper*comp/factorial(k)
   top=1
   for j in range(1,k):top*=t-k*d+j
   require(left==Q(top,2**r*(r+1)));counts['duration_factor_exact']+=1
# explicit permutation count for all k<=8
for r in range(1,5):
 k=2*r; pi=tuple(i^1 for i in range(k))
 def one_cycle(p):
  x=p[0]; n=1
  while x: x=p[x]; n+=1
  return n==k
 cnt=sum(one_cycle(s) and one_cycle(tuple(s[pi[i]] for i in range(k))) for s in permutations(range(k)))
 require(cnt==(factorial(k-1)//(r+1) if r%2==0 else 0));counts['cycle_permutation_exact']+=1
# Float logs only for asymptotic rate replay; all exact identities above rational.
# Chart power C=20 used for a stress-test, not a theorem-dependent constant.
rows=[]
for A in [6,8,10]:
 for lN in [1e4,3e4,1e5,3e5,1e6]:
  ll=log(lN); logL=.5*lN+A*ll; logd=.5*lN+2*ll
  r=ceil(lN/ll);r+=r%2;k=2*r
  logB=log(10)+lN-logL # ceil immaterial at these asymptotic scales
  require(logB>log(4)+lN-logL);counts['name_color_count']+=1
  d_over_s=exp(logd-logL); require(k*d_over_s<1)
  # sum log(1+(j-k d)/s); j/s below binary range for these tests
  logdur_error=(k-1)*log1p(-k*d_over_s)
  logZ=(log(2)*(r+1)+log(r+1)+2*logB)/r + 2*(lN-logL)-logdur_error/r
  log_chart_capacity=lN-log(r)-20*log(ll)
  margin=log_chart_capacity-logZ
  require(margin>0)
  ratio_entropy=(k*2*exp(lN-logL-.5*lN)*lN)
  require(ratio_entropy<1e-4)
  require(abs(logdur_error)<1e-4)
  counts['capacity_rates']+=1
  rows.append({'A':A,'logN':int(lN),'r':r,'log_margin':round(margin,6),'KlogN_over_sqrtN':ratio_entropy,'log_duration_error':logdur_error})
print(json.dumps({'counts':counts,'rate_rows':rows},sort_keys=True,indent=2))
