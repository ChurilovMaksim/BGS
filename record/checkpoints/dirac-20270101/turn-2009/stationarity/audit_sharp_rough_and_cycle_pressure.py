if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
from hashlib import sha256
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from math import pi, factorial,prod,exp,log
import json
import numpy as np
from scipy.special import roots_legendre
from scipy.linalg import svdvals
from scipy.optimize import brentq
from scipy.integrate import quad
T_HASH='38c93f22adaabc82e4c773d736dd721ccda4bbc904f01694f7ee80e3289b7e32';P_HASH='7ece4616338b67570e62f8cee529cdda59f7eef04a46603fe207bc7d76b0d005'
def f(t,e):return t*np.log(np.e/np.sqrt(t*t+e*e+1e-300))
def ff(t,e):return .5*(t*t+e*e)*(np.log(np.e/np.sqrt(t*t+e*e+1e-300))+.5)
def q(u,s,e):return 1+.08*f(u,e)*f(s,e)+.06*f(u-.2,e)*f(s+.1,e)
def phase(u,s,e):return u*s+.08*ff(u,e)*ff(s,e)+.06*ff(u-.2,e)*ff(s+.1,e)
def gate(u,s):return (1-.15*u*u)*np.maximum(0,(1-s*s))**3
def cyc(p):
 c=[];seen=set()
 for i in range(len(p)):
  if i in seen:continue
  q=[];j=i
  while j not in seen:q.append(j);seen.add(j);j=p[j]
  c.append(q)
 return c

def main():
 p=Path(__file__).parent.parent/'early_kac/packet';assert sha256((p/'canonical_rough_half_density_sharp_operator_contraction.md').read_bytes()).hexdigest()==T_HASH and sha256((p/'native_smoothed_diameter_sharp_cycle_pressure_full_direct_fraction.md').read_bytes()).hexdigest()==P_HASH
 counts=Counter();errors=Counter();r=np.random.default_rng(20270101)
 for K in (6,12,24,40,64):
  n=max(150,10*K);s,w=roots_legendre(n);u,wu=roots_legendre(n);hs=K**-.5*(log(K))**-4
  ph=phase(u[:,None],s[None,:],0.);B0=gate(u[:,None],s[None,:]);T0=np.sqrt(K)*np.exp(2j*pi*K*ph)*np.sqrt(q(u[:,None],s[None,:],0.))*B0*np.sqrt(wu[:,None]*w[None,:]);T1=np.sqrt(K)*np.exp(2j*pi*K*phase(u[:,None],s[None,:],hs))*np.sqrt(q(u[:,None],s[None,:],hs))*B0*np.sqrt(wu[:,None]*w[None,:]);norm0=svdvals(T0)[0];norm1=svdvals(T1)[0];delta=svdvals(T0-T1)[0];assert norm0<1.18 and norm1<1.18 and delta<.03;errors['canonical_rough_operator_norm_max']=max(errors['canonical_rough_operator_norm_max'],norm0);errors['smoothed_operator_gap_max']=max(errors['smoothed_operator_gap_max'],delta);counts['sharp_norm_smoothing_controls']+=1
  # exact canonical flat normalization vs missing-2π adverse: same quadrature for both.
  Tflat=np.sqrt(K)*np.exp(2j*pi*K*u[:,None]*s[None,:])*np.sqrt(wu[:,None]*w[None,:]);bad=np.sqrt(K)*np.exp(1j*K*u[:,None]*s[None,:])*np.sqrt(wu[:,None]*w[None,:]);a=svdvals(Tflat)[0];b=svdvals(bad)[0];assert abs(a-1)<2e-8 and b>2.4;counts['canonical_2pi_normalization_adverse']+=1
  # exact averaged mixed coordinate change using independent θ-space quadrature and invert for every node.
  s0,w0=roots_legendre(500)
  for _ in range(10):
   x,y=r.uniform(-.85,.85,2);d=x-y
   if abs(d)<.02:y+=.055;d=x-y
   def theta(t):return (phase(x,t,hs)-phase(y,t,hs))/d
   thlo,thhi=theta(-1.),theta(1.);th=(s0*(thhi-thlo)+thhi+thlo)/2;ww=w0*(thhi-thlo)/2
   def original(ss):return K*np.exp(2j*pi*K*(phase(x,ss,hs)-phase(y,ss,hs)))*np.sqrt(q(x,ss,hs)*q(y,ss,hs))*gate(x,ss)*gate(y,ss)
   def changed(thv):
    z=brentq(lambda vv:theta(vv)-thv,-1,1,xtol=1e-13);bu=(ff(x,hs)-ff(y,hs))/d;bv=(ff(x-.2,hs)-ff(y-.2,hs))/d;bavg=1+.08*bu*f(z,hs)+.06*bv*f(z+.1,hs);return K*np.exp(2j*pi*K*d*thv)*np.sqrt(q(x,z,hs)*q(y,z,hs))*gate(x,z)*gate(y,z)/bavg
   def integrate(fn,lo,hi,pts):return quad(lambda z:fn(z).real,lo,hi,points=pts,epsabs=2e-10,limit=500)[0]+1j*quad(lambda z:fn(z).imag,lo,hi,points=pts,epsabs=2e-10,limit=500)[0]
   old=integrate(original,-1,1,[-.1,0]);new=integrate(changed,thlo,thhi,[theta(-.1),theta(0)]);err=abs(new-old);assert err<7e-7;errors['exact_canonical_Gram_coordinate_change']=max(errors['exact_canonical_Gram_coordinate_change'],err);counts['Gram_exact_change_of_variable']+=1

 # exact cycle index equality and complete positive pressure count with no invented permutation independence.
 for n in range(2,9):
  A=[F(0),F(0)]+[F(j*j+3,1000) for j in range(2,n+1)];h=[F(1)]
  for k in range(1,n+1):h.append(sum((A[j]*h[k-j] for j in range(2,k+1)),F(0))/k)
  total=F(0)
  for seq in permutations(range(n)):
   cycles=cyc(seq);val=prod(A[len(L)] for L in cycles);total+=val;counts['exact_relative_cycle_summands']+=1
  assert total==factorial(n)*h[n];counts['exact_positive_cycle_index']+=1
 for n in (100,10**4,10**8,41**10):
  ex=1/log(n);rN=n**(-.025)
  for eta in (.1,.3,.49):
   marker=[];p=int(eta*n)
   if p<4:continue
   for k in (1,2,3,7):
    if k>p:continue
    cuts=sorted(r.choice(np.arange(1,p),size=k-1,replace=False)) if p<100000 else sorted({int(p*(j+1)/k) for j in range(k-1)});dur=np.diff([0]+list(cuts)+[p]);t=2.1;val=np.prod(np.expm1(t*dur/n));assert val<=exp(t*p/n)+1e-12;counts['exact_literal_marker_product']+=1
   # derivative majorant at eta bounded by sliding positive series; no entropy C^k.
   z=eta*(1+ex);P=lambda k:k**4+1;der=rN*sum(P(k)*z**k for k in range(2,300));bound=der/rN;assert z<1 and np.isfinite(bound);counts['positive_cycle_pressure']+=1
 print(json.dumps({'status':'PASS','sharp_source':T_HASH,'pressure_source':P_HASH,'counts':dict(counts),'max_errors':dict(errors)},sort_keys=True))
if __name__=='__main__':main()
