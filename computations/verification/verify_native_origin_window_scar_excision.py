if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from random import Random
from itertools import product
from collections import Counter
import json

def arc_segments(x,L,N):return [(max(F(0),x+a*N-L),min(F(N),x+a*N+L))for a in (-1,0,1) if max(F(0),x+a*N-L)<min(F(N),x+a*N+L)]
def unionlen(segs):
 if not segs:return F(0)
 z=sorted(segs);t=F(0);left,right=z[0]
 for a,b in z[1:]:
  if a>right:t+=right-left;left,right=a,b
  else:right=max(right,b)
 return t+right-left

def run():
 r=Random(332741);un=tv=geom=mean=0; strict=0
 for N in range(2,20):
  for _ in range(35):
   vals=[F(r.randrange(2*N),2)for j in range(N)];L=F(r.randrange(1,N+1),2);bad={j for j in range(N)if r.randrange(4)==0}
   # Exact continuous common circle origin: integrand constant between finitely many endpoints; ties have zero Lebesgue measure.
   cuts=sorted({F(0),F(N)}|{a for x in vals for p in arc_segments(x,L,N) for a in p})
   event=F(0);counts=0
   for a,b in zip(cuts,cuts[1:]):
    y=(a+b)/2; labels=[j for j,x in enumerate(vals) for k in (-1,0,1)if -L<=x+k*N-y<L]
    if set(labels)&bad:event+=b-a
    counts+=len(labels)*(b-a)
   masks=[s for j in bad for s in arc_segments(vals[j],L,N)]; assert event==unionlen(masks)<=2*L*len(bad) and counts/N==2*L;un+=1;mean+=1
   # On the half-grid, compare the actual laws of the complete restricted point multisets, not expectations of counts.
   all_law=Counter();keep_law=Counter();mismatch=0
   for z in range(2*N):
    y=F(2*z+1,4); full=[];keep=[]
    for j,x in enumerate(vals):
     for k in (-1,0,1):
      u=x+k*N-y
      if -L<=u<L:
       full.append(u)
       if j not in bad:keep.append(u)
    f,k=tuple(sorted(full)),tuple(sorted(keep));all_law[f]+=1;keep_law[k]+=1;mismatch+=f!=k
   dif=F(sum(abs(all_law[a]-keep_law[a])for a in all_law.keys()|keep_law.keys()),2)
   assert dif<=mismatch and F(mismatch,2*N)==event/N;tv+=1;strict+=dif<mismatch
 for n in range(2,15):
  for a in range(1,n+1):
   d=F(a,n)
   for b in range(a):
    sigma=F(b,n);crit=(1-d)/(1-sigma)
    for gap in (F(1,5),F(2,7)):
     s=crit+gap; eps=(s*(1-sigma)-(1-d))/2; assert eps>0 and (1-d+eps-s*(1-sigma))==-eps
     # Group enough tower levels that exponent is integral. Positive-dimensional cover => genuine geometric tail.
     ratio=F(1,41**eps.numerator); assert ratio<1
     assert sum(ratio**k for k in range(3,10))==ratio**3*(1-ratio**7)/(1-ratio);geom+=1
 return dict(exact_continuous_arc_union_cases=un,exact_complete_configuration_TV_couplings=tv,strict_TV_vs_coupling=strict,exact_periodized_intensity_cases=mean,exact_Hausdorff_geometric_cost_cases=geom,scope='finite origins, common coupling and strict exponent algebra only; no computation of the true dynamical pressure')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
