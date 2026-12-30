"""Finite conditional field programming checks; no general limiting claim is computed."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:raise SystemExit("REFUSED: optimization disables the finite checks")
from fractions import Fraction as Q
import cmath,math,json,bisect
from collections import Counter

def run():
 c=Counter()
 # Exact right-half-plane analytic probe; the factor two is attained on the
 # entire threshold semicircle and cannot be dropped from this pointwise bound.
 for k in range(1,13):
  for i in range(0,13):
   for j in range(-10,11):
    x,y,t=Q(i,3),Q(j,5),Q(k,7);a=x*x+y*y
    re=(a+t*x)/(a+2*t*x+t*t)
    assert 0<=re<=1 and ((re>=Q(1,2))==(a>=t*t))
    c['rational_right_halfplane_threshold_equivalences']+=1
 for h in range(1,13):
  z=Q(h,19);t=Q(h+1,7);x=t*(1-z*z)/(1+z*z);y=t*2*z/(1+z*z)
  assert x>=0 and x*x+y*y==t*t
  assert (x*x+y*y+t*x)/(x*x+y*y+2*t*x+t*t)==Q(1,2)
  c['sharp_probe_threshold_equalities']+=1
 # Long macroblocks with different rational clustered motifs and integer fill.
 # Check both one-sided CDF boundaries of every eigenlabel and that rank thinning
 # keeps the primitive small, even for awkward nondivisible spectral sizes.
 for n in (71,109,160,301,509):
  for d in (2,3,7):
   lengths=[round(j*n/d) for j in range(d+1)]
   for typ in (0,1):
    B=[];pmax=0
    for j in range(d):
     l,r=lengths[j:j+2];p=3+(j+typ)%4;pmax=max(p,pmax)
     off=[Q(2*t+1,2*p*p) if not ((j+typ)%2) else p-Q(2*(p-t)-1,2*p*p) for t in range(p)]
     count=(r-l)//p
     for z in range(count):B.extend(l+z*p+v for v in off)
     B.extend(Q(s)+Q(1,2) for s in range(l+count*p,r))
    assert len(B)==n and B==sorted(set(B))
    for k in (3,n//5,n//2,n-2):
     remove=[i for i in range(n) if (i+1)*k//n-i*k//n==1]
     assert len(remove)==k;ss=set(remove)
     for j,x in enumerate(B):
      for u in (j,j+1):
       th=u*k//n;raw=u-x;ret=u-th-Q(n-k,n)*x
       assert abs(raw)<=pmax and u*k-n*th in range(n)
       assert ret==(1-Q(k,n))*raw+(Q(k*u,n)-th)
       assert abs(ret)<=pmax+1
       c['exact_thinned_cdf_endpoint_controls']+=1
     for h in (1,2,3,7):
      coeff=sum(cmath.exp(2j*math.pi*h*float(x)/n) for i,x in enumerate(B) if i not in ss)
      assert abs(coeff)<=2*math.pi*h*(pmax+1)+1e-10
      c['true_retained_complex_short_powers']+=1
    # Finite repeated eigenangle field vs the symmetric period identity.
    # The all-array test is exact up to floating error, for unrelated periods.
    for q in (2,3,5):
     phi=.137;w=-.11+.42j
     atoms=[(x+j*n) for j in range(q) for x in B]
     cp=lambda arr,p:sum(math.pi/p/cmath.tan(math.pi*(float(x)-phi-w)/p) for x in arr)
     assert abs(cp(B,n)-cp(atoms,n*q))<2e-11
     c['actual_folding_full_secular_fields']+=1
 # Null vs two correlations with identical marginals, and a conditional shape
 # statistic detecting which law was used. Uniform phase discretized in pairs.
 for h in range(3,29):
  cases=[(t,s,d) for t in range(h) for s in (-1,1) for d in (-1,1)]
  # Fix r as a function of t only. Drift sign is an independent fair pair.
  marg=lambda mode:Counter((t,1 if mode*s>0 else 2) for t,s,_ in cases)
  assert marg(1)==marg(-1)
  a=sum(s*(1 if s>0 else 2) for _,s,_ in cases)
  b=sum(s*(2 if s>0 else 1) for _,s,_ in cases)
  assert a==-b and a!=0;c['same_marginal_different_joint_controls']+=1
 return dict(status='PASS',checks=dict(sorted(c.items())),scope='finite right-half-plane, eigenlabel, periodic-field and joint-correlation controls only')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
