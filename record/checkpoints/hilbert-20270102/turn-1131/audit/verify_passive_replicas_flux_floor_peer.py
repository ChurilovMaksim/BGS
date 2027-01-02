"""Inverse depth-coordinate and energy controls for passive replicated zero identification; no native asymptotic claim."""
import numpy as np
from scipy.special import roots_genlaguerre,gammainc
from scipy.integrate import quad
from fractions import Fraction as F
import math,json
from collections import Counter
C=Counter();M={}
def ck(k,t):
 if not t: raise ValueError(k)
 C[k]+=1
def peak(k,u):M[k]=max(M.get(k,0.),float(abs(u)))
def depth_cut(d,coef,k):
 # Solve REAL tangential equation at fixed depth (not an eigenvalue root as index weight varies).
 sites,exps,cc=coef;u=-k
 for _ in range(10):
  s=d*(u+1j); imag=1j*cc+2j*sum(e/(s-t) for e,t in zip(exps,sites))
  dp=-2j*sum(e/(s-t)**2 for e,t in zip(exps,sites))
  err=((u+1j)*(1-imag)).real
  de=(1-imag-d*(u+1j)*dp).real; u-=err/de
 s=d*(u+1j); E=1j*cc+2j*sum(e/(s-t) for e,t in zip(exps,sites));g=(s*(1-E)/(2j)).real
 return u,g,abs(2j*g/s+E-1)
def nodes(shape,q=15):
 x,w=roots_genlaguerre(q,shape-1);return list(zip(x,w/math.factorial(shape-1)))
for m in (1,2,4,6):
 for tag in (-1.71,.32,2.4):
  for sites,ms in (((-.94,2.3),(2,3)),((-3.2,1.3),(1,4))):
   # Constant in meromorphic finite sum is NOT the fixed regularization tag in (1).
   center=.65
   cc=tag+2*m*center/(1+center*center)+2*sum(k*(center+t)/(1+(center+t)**2) for t,k in zip(sites,ms))
   ref=0.;ints=np.zeros(4); slope_bias=0.;slope_debias=np.zeros(2)
   for e1,w1 in nodes(ms[0]):
    for e2,w2 in nodes(ms[1]):
     ee=(e1,e2);k=cc+2*sum(e/(-t) for e,t in zip(ee,sites));ww=w1*w2
     ref+=ww*(1+k*k)**m/(2**m*math.factorial(m))
     for i,d in enumerate((2e-10,1e-10,5e-11,2.5e-11)):
      u,g,err=depth_cut(d,(sites,ee,cc),k)
      ck('fixed_depth_inverse_root_and_Gamma_positive',g>0 and err<7e-13)
      prob=gammainc(m,g)
      ints[i]+=ww*prob/d**m
      if i==3:
       den=(1+u*u)**m
       slope_debias+=ww*prob/d**m/den*np.array([1.,-u])
   rel=abs(ints[-1]/ref-1);peak('three_site_depth_prefactor_relative',rel)
   ck('three_site_constant_from_independent_depth_coordinates',rel<4e-6)
   for i in range(3):
    off=math.log(ints[i]/ints[i+1])/math.log(2)
    peak('multiplicity_slope_error',off);ck('recover_integer_from_adjacent_depth_octaves',abs(off)<2e-5)
   recoveredK=slope_debias[1]/slope_debias[0]
   refK=cc+2*sum(k/(-t) for k,t in zip(ms,sites));peak('tag_debias_error',recoveredK-refK)
   ck('slope_debias_recovers_regularized_tag_after_local_finite_part',abs(recoveredK-refK)<5e-6)
# Blank intervals: strong random centered far tail does not make a false physical site.
for L in (3,7,30):
 for U in (-.37,.11,.41):
  rng=np.random.default_rng(L+45); pp=np.r_[-np.arange(1,L+1),np.arange(1,L+1)]
  marks=rng.gamma(2,1,len(pp)); A=2*sum(marks/(np.abs(pp)-.5)**2)
  for d in (.1,.002,.00031):
   H=2j*sum(marks/(U+1j*d-pp))
   ck('empty_rectangle_no_positive_height_without_large_A',0<H.real<=d*A)
for c0 in (-2.4,-.14,.36,1.9):
 for g in (.014,.44,1.7):
  z=2j*g/(1-1j*c0);pc=2j*g/(1+1j*c0)
  ck('depth_only_cannot_determine_tag_sign',abs(z.imag-pc.imag)<1e-16 and abs(z.real-pc.real)>1e-5)
# Direct flux-floor angular integral midpoint discrete for CUE finite covariance; compare to the exact closed form and rational sums.
for n in (2,3,7,16,41,98):
 ker=(n-1)*(n-2)/(3*n**2)
 N=413;k=np.arange(1,n);p=2*np.pi*(np.arange(N)+.5)/N
 twice=2*(1-np.cos(p[:,None]*k))@(n-k)
 B=ker+np.mean(twice/np.sin(p/2)**2)/n**3
 peak('exact_CUE_flux_angular_quadrature_error',B-(n-1)/n)
 ck('determinantal_CUE_energy_normalization',abs(B-(n-1)/n)<3e-13)
 h=sum(F(4*j*(n-j),n**3) for j in range(1,n))+F((n-1)*(n-2),3*n**2)
 ck('exact_rational_CUE_energy',h==F(n-1,n))
# Sine pair integral via positive truncations, independent direct integration with explicit large-tail bracket.
def fun(u):
 return (1-(np.sinc(u/(2*np.pi)))**2)/u**2 if u>1e-5 else 1/12
for R in (15,35,100,250):
 q=quad(fun,0,R,epsabs=1e-12,limit=500)[0]
 lo=2*(q+1/R-4/(3*R**3));hi=2*(q+1/R)
 ck('positive_truncated_Sine_pair_energy',lo<=np.pi/3<=hi)
# A single squeezed pair has negligible local effect from a uniform origin but arbitrarily large flux: no converse.
for n in (11,53,211,997):
 angles=2*np.pi*np.arange(n)/n;angles[1]=n**-3
 dif=(angles[:,None]-angles)[~np.eye(n,dtype=bool)]
 fld=sum(np.sin(dif/2)**-2)/n**3
 ck('clock_weak_not_flux_converse',fld>7.5*n**3)
 for r in (.25,1,2):
  ck('uniform_root_change_bound_for_one_modified_label',2*r/(2*np.pi*n)<1)
print(json.dumps({'total':sum(C.values()),'counters':dict(sorted(C.items())),'maxima':M,'scope':'reverse three-site finite-depth Gamma integration; finite positive fixtures, no replication agreement or native uniform inverse-energy conclusion'},sort_keys=True,indent=2))

