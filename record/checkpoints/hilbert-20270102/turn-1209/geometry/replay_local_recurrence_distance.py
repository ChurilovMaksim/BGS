"""Finite witness of compact parity profile ranks, actual native Gaussian blocks, every-window exclusion guards."""
import math,collections,random,json
from scipy.special import sici
import numpy as np
import mpmath as mp
r=random.Random(741330);mp.mp.dps=140;lp=3+2*mp.sqrt(2);la=float(lp); A=mp.pi/mp.sqrt(2)
def H(t):
 if t>19:return 0.
 z=la**t
 if t<-9:return z*(1-1/la)-z**3*(1-la**-3)/18
 return float(sici(z)[0]-sici(z/la)[0])
def C(th,i):return sum(H(th-v)*H(th-i+v) for v in range(min(0,i)-20,max(0,i)+21))
def vp(t):
 if not t:raise AssertionError
 k=0
 while t%41==0:k+=1;t//=41
 return k
def K(d,n):
 return 0 if d<1 else (1 if d%5 else 41**(2*min(n,1+vp(d//5))))
cnt=collections.Counter();sv=1.;ctrl=float("inf");actual=1.
for j0 in range(41):
 th=j0/40;cache={i:C(th,i) for i in range(-60,83)}
 for phase in (-2,-1,0,1,2,3):
  for p in (1,2,3,5,8,11):
   M=np.array([[cache[phase+2*(t+j)] for j in range(p)] for t in range(-14,15)])
   vals=np.linalg.svd(M,compute_uv=False)
   assert min(vals)>.00001;sv=min(sv,min(vals));cnt['bare_parity_filter_full_rank_blocks']+=1
  # Quadratic polynomial annihilates the bare leading asymptotic geometric factor; still not the entire profile.
  c=np.array([1.,-34.,1.]);assert abs(1-34*la**-2+la**-4)<1e-14
  m=max(abs(M[:,:3]@c));assert m>.1;ctrl=min(ctrl,m);cnt['exact_algebraic_annihilator_of_leading_tail_adverse']+=1
for n,s in ((5,3),(7,3),(9,4),(12,4)):
 T=mp.log(A)/mp.log(lp)+n*mp.log(41)/mp.log(lp)
 P=5*41**s;Kp=41**(2*(s+1))
 for d in (P,P*9,P*33):
  for parity in [0,1]:
   qd=int(2*mp.floor((2*T-d-parity)/2+mp.mpf('.5'))+parity)
   th=float(T-mp.floor(T));s0=int(d+qd-2*mp.floor(T));J={v:C(th,v+s0) for v in range(-147,147)}
   M=np.array([[sum(K(d+e,n)*J[e+2*(t+j)] for e in range(-95,96))/Kp for j in range(6)] for t in range(-12,13)])
   m=min(np.linalg.svd(M,compute_uv=False));actual=min(actual,m)
   assert m>.01
   cnt['native_weighted_six_column_bare_blocks']+=1
# Native 41-adic moving intervals crossing a truly gigantic high-valuation center, sizes O(log N);
# compare union-of-highs versus actual destructive neighborhoods, without enumerating the tower N.
C0=24
for U in (7,17,88,351,1500):
 for s in (1,2):
  if s>U//2:continue
  # Physical j0 around d*=5*41^U with (fixed) N=41^(U+3); represent all d by relative coordinates.
  P=5*41**s;L0=C0*(U+2); E=40*L0;A0=math.ceil(41**s/C0)-1
  for shift in (-E//2,-L0,-E+L0,L0,2*E):
   start=shift;stop=shift+E;d0=5*41**U
   cand=set(e for e in range(start+(-start)%P,stop+1,P) if (e//P)%41)
   dangerous={}
   step=5*41**A0
   for e in range(start-L0+(-(start-L0))%step,stop+L0+1,step):
    v=vp((d0+e)//5);rad=C0*(v+1)
    if rad>=41**s:dangerous[e]=rad
   u0=0
   while 41**u0<E+2*L0+2:u0+=1
   assert sum(vp((d0+e)//5)>=u0 for e in dangerous)<=1
   bad=set()
   for e,rad in dangerous.items():
    for a in range(e-rad+(-(e-rad))%P,e+rad+1,P):
     if a in cand and abs(a-e)>=41**s:bad.add(a)
   assert len(cand-bad)>=len(cand)*.84
   cnt['exact_native_logarithmic_sieve_windows']+=1;cnt['alternatively_erased_candidates']+=len(bad)
   cnt['arithmetic_candidates_actually_retained']+=len(cand-bad)
assert cnt['alternatively_erased_candidates']>0
out=dict(cnt);out.update(minimum_tested_compact_singular_value=sv,minimum_true_bare_block_singular_value=actual,
 minimum_tested_leading_annihilator_output=ctrl)
print(json.dumps(out,indent=2,sort_keys=True))
