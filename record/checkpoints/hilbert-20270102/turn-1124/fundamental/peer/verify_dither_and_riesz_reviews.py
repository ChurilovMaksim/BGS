"""Independent finite tests for dither covariance and Riesz chart, not native asymptotics."""
if not __debug__: raise RuntimeError("no optimization mode")
import json, math
from fractions import Fraction as Q
import numpy as np
rng=np.random.default_rng(10387)
# Rational proper complex cubature exact for all scalar moments used by the dither covariance.
samples=[(Q(0),Q(0),Q(1,2))]+[(Q(x),Q(y),Q(1,8)) for x in [-1,1] for y in [-1,1]]
cov,indep=0,0
for j in range(13):
 q=Q(j,12); u=(1-q*q)/(1+q*q);v=2*q/(1+q*q)
 for a in range(-4,5):
  for b in range(-3,4):
   vals=[((u*a+v*x)**2+(u*b+v*y)**2,p) for x,y,p in samples]
   m=sum(w*p for w,p in vals);var=sum((w-m)**2*p for w,p in vals)
   assert m==u*u*(a*a+b*b)+v*v
   assert var==v**4+2*v*v*u*u*(a*a+b*b)
   assert sum((w-m)*(ww-m)*p*pp for w,p in vals for ww,pp in vals)==0
   cov+=1;indep+=1
# Exact Fourier-power input with a zero on the circle, but four-fold autocorrelation bounded below.
# Plus positive finite atomic quadratures with matching low modes to stress endpoint discrepancies.
spectra=grams=arcs=zero=0;worst=1.;out=0.
for d in range(1,8):
 f={k:Q((-1)**abs(k)*math.comb(2*d,d+k),math.comb(2*d,d)) for k in range(-d,d+1)}
 assert sum(f.values())==0;zero+=1
 h={k:a**4 for k,a in f.items()}
 t=np.arange(1024)*2*np.pi/1024
 s=sum(float(v)*np.exp(1j*k*t) for k,v in h.items()).real
 assert min(s)>1e-10;worst=min(worst,float(min(s)));spectra+=len(s)
 for n in [5,9,13,22]:
  T=np.array([[float(h.get(i-j,0)) for j in range(n)] for i in range(n)])
  assert np.linalg.eigvalsh(T).min()>=min(s)-1e-8;grams+=1
  for G in [2*n+2*d+1,3*n+2*d+1]:
   th=np.arange(G)*2*np.pi/G; xx=sum(float(v)*np.exp(1j*k*th) for k,v in h.items()).real/G
   assert np.min(xx)>0
   for k in range(-n,n+1): assert abs(np.sum(xx*np.exp(1j*k*th))-float(h.get(k,0)))<2e-14
   for _ in range(27):
    a=float(rng.uniform(0,2*np.pi));b=float(rng.uniform(a,2*np.pi))
    fun=(b-a)/(2*np.pi)*float(h[0])+sum(float(v)*(np.exp(1j*k*b)-np.exp(1j*k*a))/(2j*np.pi*k) for k,v in h.items() if k).real
    z=abs(xx[(th>=a)&(th<b)].sum()-fun);out=max(out,float(z*n))
    assert z<=4./n;arcs+=1
print(json.dumps({"exact_dither_mean_and_variance_cases":cov,"exact_independent_dither_cross_checks":indep,"fourfold_positive_density_values":spectra,"analytic_zero_input_examples":zero,"finite_toeplitz_lower_tests":grams,"atomic_matching_low_mode_arcs":arcs,"smallest_checked_normalized_fourfold_density":round(worst,9),"max_resolution_scaled_arc_discrepancy":round(out,9)},sort_keys=True))
