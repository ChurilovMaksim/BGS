"""Cross-check using absolute-coordinate simplex moments with TWO uncapped gaps,
not the author's reduced/size-biased formula with no uncapped gap."""
from fractions import Fraction as F
from math import comb,factorial,exp,log
import numpy as np
from bisect import bisect_left
from collections import Counter
import json
cnt=Counter()
def abs_formula(j,k,s):
 t=(1-s)/s
 return F(s**k*factorial(k)*factorial(j),factorial(j+k))*sum(comb(j-1,h)*comb(k+1,h+1)*max(F(0),1-h*t)**(j+k) for h in range(min(j-1,k)+1))
def rel_formula(j,k,s):
 p=k+1;c=1-s
 return F(factorial(p)*factorial(j-1),factorial(p+j-1)*s**j)*sum(comb(j,h)*comb(p-1,h-1)*max(F(0),1-h*c)**(j+k) for h in range(1,min(j,p)+1))
for j in range(2,20):
 for k in range(13):
  for den in range(2,15):
   for num in range(1,den):
    s=F(num,den)
    a=abs_formula(j,k,s);assert a==rel_formula(j,k,s)
    if s<=F(1,2):
     assert a==s**k*F(factorial(k+1)*factorial(j),factorial(j+k))
    cnt['independent_exact_absolute_vs_weighted_moments']+=1
# Exact two-site variance inequalities at all rational admissible cut levels.
for j in range(2,39):
 for v in range(50):
  t=F(v,39);a=max(F(0),1-t);b=max(F(0),1-2*t)
  mean=a**(j+1)/(j+1)
  distinct=b**(j+2)/((j+1)*(j+2))
  assert distinct<=mean**2
  cnt['interior_excess_negative_covariances']+=1
# Supplementary direct sorted-uniform / exponential comparison, Gamma, rare
# edge and dense regime. Pairwise Laplace errors are sampling diagnostics.
rg=np.random.default_rng(90777)
for j in (20,111,501):
 for off in (-2,0,2):
  a=log(j)+off;s=1/(1+a/j)
  n=6000;zs=[]
  for _ in range(12):
   x=np.sort(rg.random((n//12,j)),axis=1)
   dif=np.diff(x,axis=1)
   z=j*(x[:,0]+1-x[:,-1]+np.maximum(0,dif-a/j).sum(axis=1))
   zs.extend(z)
  lam=exp(-off)
  true=(2+(j-1)*max(0.,1-a/j)**(j+1))*j/(j+1)
  assert abs(np.mean(zs)-true)<.16
  if j==501:
   err=abs(np.mean(np.exp(-.4*np.asarray(zs)))-(1.4)**(-2)*exp(-lam*.4/1.4))
   assert err<.04
  cnt['absolute_uniform_histories']+=n
print(json.dumps(dict(status='PASS',**cnt),sort_keys=True))
