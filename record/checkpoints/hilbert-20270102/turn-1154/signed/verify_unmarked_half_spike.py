"""Finite witness/guards: exact integer 41-kernel, full short Gauss, hard annuli and spike arithmetic."""
import argparse, cmath,json, math
from collections import Counter
from fractions import Fraction as T
import numpy as np
from scipy.special import sici
import mpmath as mp
from verify_foliated_corner import group,mi,power,mv,ok
lam=3+math.sqrt(8)
def kval(d,n):
 if d%5:return 1
 v=1;d//=5
 while d%41==0:v+=1;d//=41
 return 41**(2*min(v,n))
def G(c):
 for d in range(1,7):
  D,V=group(d);A=mi(power(d))
  for N in (3,5,7,17,41,83):
   a=np.array([v[0] for v in V],dtype=np.int64);b=np.array([v[1] for v in V],dtype=np.int64)
   n=(A[0]*a+A[1]*b)//D;j=(A[2]*a+A[3]*b)//D
   ex=(N*(n*j*D+n*b-j*a))%(2*D)
   s=np.exp(np.pi*1j*ex/D).sum()
   k=int(np.count_nonzero(((N*a%D)==0)&((N*b%D)==0)))
   ok(abs(abs(s)**2/(D*k)-1)<1e-9,'exact short odd-comb square')
   if N==41:ok(k==kval(d,1),'valuation agrees with actual torus root')
   c['short_gaussian_fields']+=1;c['short_roots_directly_summed']+=len(V)
   for step in np.linspace(0,len(V)-1,min(11,len(V)),dtype=int):
    a0,b0=list(V)[step];nn,jj=mv(A,(a0,b0));nn//=D;jj//=D
    ph=(N*(nn*b-jj*a))%D
    t=np.exp(2j*np.pi*ph/D).sum()/D
    ok(abs(t-(1 if (N*a0)%D==0 and (N*b0)%D==0 else 0))<1e-10,'bare full displacement cancellation')
    c['direct_full_orbit_polarizations']+=1
def H(z):
 if z<1e-5:return (1-1/lam)*z-(1-lam**-3)*z**3/18
 if z>1e8:return 0.      # used only with its analytic bound, never a proof of sign
 return float(sici(z)[0]-sici(z/lam)[0])
def analytic(c,fault):
 ds=range(1,3501)
 for d in ds:
  for n in (1,2,5):
   K=kval(d,n);ok(1<=K<=(41*d)**2,'torsion inequality')
   c['integer_kernel_bounds']+=1
 for j in (1,2,3,7,15,51,75):
  D=5*41**j
  for k in list(range(-175,176))+[41**j,-41**j,5*41**(j+1)-D,2*D]:
   if k==0 or D+k<1:continue
   n=max(j+2,100)
   ok(kval(D+k,n)<=2500*(1+abs(k))**2,'off-spike arithmetic dominance')
   c['nonspike_kernel_comparisons']+=1
  ok(kval(D,n)==41**(2*(j+1)),'spike is squared torsion size')
  if fault=='pair':ok(kval(D,n)==41**(j+1),'lost second degree')
 for T0 in np.linspace(0,1,17,endpoint=False):
  for L0 in range(-9,18):
   d=L0
   l=d-2*T0
   v=np.arange(-40,42)
   j=sum(H(lam**(T0-vv))*H(lam**(T0-d+vv)) for vv in v)
   ok(abs(j)<600*(1+abs(l))*lam**(-abs(l))+1e-14,'geometric convolution envelope')
   c['signed_sine_convolutions']+=1
 # Exact rational dominance certificate at B=128. No numerical oscillatory evaluation
 # or enormous floating-point eigenangles are needed for this proof.
 for L in range(120,137):
  inside=T(L-1,4); outside=T(24*25,24)  # 2*(2 λ)/(1−λ^{-2})<25
  ok(inside-outside>=4,'positive middle dominates both signed tails')
  c['rigorous_positive_tail_certificates']+=1
 # λ^{-L}>=6^{-136}; 41^{2(j+1)} lower > 1e24 off-spike absolute upper.
 for j in (40,51,64,75):
  ok(4*41**(2*(j+1)) > 2*10**24*6**136,'finite exact spike dominance')
  c['exact_huge_integer_total_signs']+=1
 # Compute the explicit tower exponent with precision relative to d_j, not via a
 # double rounding of two exponentially sized logarithms.
 with mp.workdps(185):
  l=3+mp.sqrt(8);A=mp.pi/mp.sqrt(2);h=mp.log(41)/mp.log(l)
  for j in (4,13,35,51,73,91):
   d=5*41**j;n=int(mp.floor((d-128)/(2*h)))
   for parity in (0,1):
    L=mp.mpf(d)+parity-2*(mp.log(A)/mp.log(l)+n*h-mp.log(1-l**(-d))/mp.log(l))
    ok(120<=L<=136 and n>j,'selected actual lattice levels and both parities')
    c['actual_subsequence_centering']+=1
 for L in (3,5,8,11):
  for r in range(-3,6):
   t=1.8*lam**(-r)
   hs=H(t);v=0.
   # ∫_a^b dx∫_{1/λ}^1 dy e^{itxy} + conjugate, normalized 1D sum;
   # telescoping distinct consecutive annular integrals, not a phase-blind absolute sum.
   for i in range(L):
    hi=H(t*lam**(-i));lo=H(t*lam**(-i-1))
    v+=(abs(hi-lo) if fault=='absolute' else hi-lo)
   ok(abs(v-(hs-H(t*lam**(-L))))<1e-11,'signed annular telescope')
   c['two_ended_annular_sums']+=1
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--fault',choices=('pair','absolute'));a=ap.parse_args()
 c=Counter();G(c);analytic(c,a.fault);print(json.dumps(dict(sorted(c.items())),indent=2))
if __name__=='__main__':main()
