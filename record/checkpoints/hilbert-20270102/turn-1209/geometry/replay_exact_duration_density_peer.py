"""Independent checks for the exact-duration difference and the sparse deletion counting argument."""
import math,itertools,random,json
from collections import Counter
import numpy as np
from scipy.special import sici
import mpmath as mp
mp.mp.dps=120
r=random.Random(58203750);cnt=Counter();l=3+2*math.sqrt(2);h=1-1/l;logl=math.log(l)
lp=3+2*mp.sqrt(2);A=mp.pi/mp.sqrt(2)
def H(t):
 if t>19:return 0.0  # endpoint bound is O(lambda^{-t}); below measured finite tolerance
 z=l**t
 if t<-9:return h*z-(1-l**-3)*z**3/18
 return float(sici(z)[0]-sici(z/l)[0])
def J(fr,L):
 L=float(L);a=min(fr,fr+L);b=max(fr,fr+L)
 return sum(H(fr-i)*H(i-fr-L) for i in range(math.floor(a)-18,math.ceil(b)+20))
minratio=float('inf')
# All fractional parts, L=B+small. Original sharp central coefficient estimated from below at L ~ 10.
for f0 in range(63):
 f=f0/63
 for Lv in range(17,55):
  L=Lv+f/2
  for x in np.linspace(.00001,1,7):
   z=float(x);val=sici(z)[0]-sici(z/l)[0]
   assert h*math.sin(1)*z<=val<=h*z+1e-14;cnt['small_sinc_annulus_bounds']+=1
  d=(J(f,L)-J(f,L+2))*l**L
  minratio=min(minratio,d/L)
  assert d>=h*h*(math.sin(1)**2-l**-2)*L-2;cnt['genuine_signed_integer_grid_differences']+=1
assert minratio>.5
# Genuine native 41-weights, both clock parities, explicit fixed finite central domination
def K(d,n):
 if d<1:return 0
 if d%5:return 1
 v=1;d//=5
 while d%41==0:d//=41;v+=1
 return 41**(2*min(n,v))
minfrac=1.
for n,s in ((5,3),(6,3),(6,4),(8,3),(9,4)):
 T=mp.log(A)/mp.log(lp)+n*mp.log(41)/mp.log(lp);fr=float(T-mp.floor(T));P=5*41**s;B=12
 for u in (1,2,7,16,29,39):
  D=P*u
  for parity in (0,1):
   q=int(2*mp.floor((2*T-D+B-parity)/2+mp.mpf('.5'))+parity)
   L0=float(D+q-2*T);ws={}
   for e in range(-95,96):
    w=J(fr,L0+e)-J(fr,L0+e+2);ws[e]=K(D+e,n)*w
   diag=ws[0];err=sum(abs(x) for e,x in ws.items() if e)
   # K<=N² for omitted near/far finite tower range; use the actual numbers in these samples.
   tail=(41.**n)**2*1000*(180+abs(L0))*l**(-94+abs(L0)+3)
   assert diag>err+tail and K(D,n)==41**(2*(s+1))
   minfrac=min(minfrac,(diag-err-tail)/diag);cnt['true_native_weight_full_witness_dominance']+=1
   assert abs(q-(2*T-D+B))<=1 and q%2==parity
  for e in range(-1280,1281,5):
   if e and abs(e)<41**s:assert K(D+e,n)==K(abs(e),n);cnt['local_valuations_away_from_candidate']+=1
# Exact analogue counting *actual excluded* candidates, avoiding the tautology that their union bound is small.
# Force nonempty removals for small bases; exercise same 41-adic count with finite native parameters as well.
def vp(v,p):
 a=0
 while v and v%p==0:v//=p;a+=1
 return a
deleted=survivors=0
for p,mul,s,N,C0 in ((2,5,2,25000,7),(3,5,2,60000,12),(5,3,2,90000,18),(41,5,1,200000,24),(41,5,1,800000,24),(41,5,2,800000,24)):
 P=mul*p**s;a=N//5;b=4*N//5
 cand=set(d for d in range(a+(-a)%P,b+1,P) if (d//P)%p)
 bad=set();bound=0;byu=Counter()
 for u in range(s+1,math.ceil(math.log(N,p))+1):
  dstep=mul*p**u
  for x in range(dstep,2*b+1,dstep):
   if x<a//2 or vp(x//mul,p)!=u:continue
   rad=C0*(u+1)
   if rad<p**s:continue
   lo=x-rad;hi=x+rad; hit=[d for d in range(lo+(-lo)%P,hi+1,P) if d in cand and abs(d-x)>=p**s]
   assert len(hit)<=1+2*rad//P
   bad.update(hit);byu[u]+=len(hit);bound+=1+2*rad//P
 # Include low-valuation neighbors using the same actual rule; at u<=s none can violate the bound for
 # survivors when C0 isn't large by comparison to p^s, but for the finite stress cases include them.
 for u in range(s+1):
  rad=C0*(u+1)
  if rad<p**s:continue
  for x in range(mul*p**u,2*b+1,mul*p**u):
   if x<a//2 or vp(x//mul,p)!=u:continue
   for d in range(x-rad+(-(x-rad))%P,x+rad+1,P):
    if d in cand and abs(d-x)>=p**s:bad.add(d)
   bound+=1+2*rad//P
 assert len(bad)<=bound
 for d in cand-bad:
  for e in range(-int(C0*(math.ceil(math.log(N,p))+2)),int(C0*(math.ceil(math.log(N,p))+2))+1):
   x=d+e
   if x%mul==0 and abs(e)>=p**s and a//2<=x<=2*b:
    assert C0*(1+vp(x//mul,p))<abs(e)
    cnt['survivor_individual_far_guard_checks']+=1
 deleted+=len(bad);survivors+=len(cand-bad);cnt['independent_sieve_families']+=1
assert deleted>0 and survivors>0
result=dict(cnt);result.update(removed_candidates=deleted,kept_candidates=survivors,
 least_tested_normalized_sinc_difference=minratio,least_bare_margin_fraction=minfrac)
print(json.dumps(result,sort_keys=True,indent=2))
