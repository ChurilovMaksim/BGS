"""Re-read registered native n=32 exact inputs and recompute the alias and RMS estimates."""
import json,sys,math
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from collections import Counter
if not __debug__: raise RuntimeError('fail closed')
cnt=Counter()
def ck(k,t):
 if not t: raise ArithmeticError(k)
 cnt[k]+=1
R=Path(__file__).resolve().parents[1]
src=json.loads((R/'base/record/audits/editorial_review_cycle35_20261228/native_finite/outputs/arb256.json').read_text())
lev=next(r for r in src['levels'] if int(r['n'])==32)
ee=F(int(lev['E_upper_e24']),10**24);ga=F(int(lev['gamma_upper_e24']),10**24);N=41**32;T=5*N//41;D=F(41,5)
Y=F(180*N*N*T,10**172);E=F(1489,10**8);G=F(761,10**6);U=F(3053,10**8);b=F(15,100);pi_hi=F(22,7)
ck('pinned_input_and_matching_units',ee<E and D*ee/4<U and ga<F(582,10**6) and D*ga/(2*F(314,100))<G and Y<F(1,10**12))
for k in range(11,15):ck('true_complex_return_remainder',k*ee+k*k*ga*ga/2+k*Y<F(25,10**5))
S=F(35648,1681);e=F(25,10**5);off=F(21864332,10**6)-S*(1-e)**2
ck('true_total_minus_four',0<off<F(670,1000))
def w(t): return max(F(0),4-16*abs(t-F(3,2)))**2
def alias(x,j):
 tt=[(k+x)/D for k in range(8,18)]
 return sum(w(t)*(2*pi_hi*t)**(2*j) for t in tt)
breaks=[F(x,20) for x in (0,5,6,7,20)]
for j,U0 in enumerate([F(245,10),F(2180)]):
 m=max(alias(x,j) for x in breaks);ck('alias_exact_rational_maxima',m<U0)
 for i in range(len(breaks)-1):
  a,b0=breaks[i:i+2]
  for k in range(31):
   u=F(k,30);x=a+u*(b0-a)
   ck('explicit_convex_interpolation',alias(x,j)<=(1-u)*alias(a,j)+u*alias(b0,j))
X=F(256,10**5);bad=F(399,10**6);h=F(15,41)
ck('exact_RMS_quadratic',X*X>G*X+b*U and D*X*X/(6*b*b)<bad)
ck('all_individual_costs',float(h)*math.sqrt(2180)*math.exp(math.pi*float(b)/2)*math.sqrt(float(D/8))*float(X)<.057 and 2*float(h)*math.sqrt(24.5*float(bad))<.073 and math.sqrt(float(S))*float(e+h*((7*pi_hi/2)*D*(G+U)/8+2*bad))<.018)
ck('strict_crossing_endpoint',(math.sqrt(1.681)+.018)**2+(math.sqrt(.670)+.130)**2<2.632<8/3)
rng=np.random.default_rng(41321123)
for T in (5,10,20,45,80):
 N=round(float(D)*T);m=np.arange(math.ceil(1.25*N),math.floor(1.75*N)+1);A=np.maximum(0,4-16*abs(m/N-1.5))
 base=np.arange(T)*float(D)
 for trial in range(30):
  d=rng.uniform(-.15,.15,T);mask=rng.uniform(size=T)<.15;d[mask]=0
  rms=np.sqrt(np.mean(d*d));badp=mask.mean()
  exact=(np.exp(2j*np.pi*np.outer(base,m)/N)*np.expm1(2j*np.pi*np.outer(d,m)/N)).sum(axis=0)/N
  ck('true_whole_displacement_DFT_band',np.linalg.norm(A*exact)<(T/N)*math.sqrt(2180)*math.exp(np.pi*.15/2)*rms+2e-12)
  holes=(np.exp(2j*np.pi*np.outer(base[mask],m)/N)*np.expm1(2j*np.pi*m*float(D)/(25*N))).sum(axis=0)/N
  ck('true_whole_holes_DFT_band',np.linalg.norm(A*holes)<=2*(T/N)*math.sqrt(24.5*badp)+2e-12)
  # Compare actual RMS of capped *combined* signed displacements to the
  # first-moment / second-moment legs without uncapping their sum.
  u=rng.laplace(size=T)*.004;v=rng.uniform(-.05,.05,T);s=np.minimum(.15,abs(u+v));eu=abs(u).mean();gv=np.sqrt(np.mean(v*v));X0=np.sqrt(np.mean(s*s))
  ck('signed_two_leg_RMS_adverse',X0**2<=.15*eu+X0*gv+2e-12)
print(json.dumps(dict(total=sum(cnt.values()),checks=dict(cnt)),sort_keys=True,indent=2))
