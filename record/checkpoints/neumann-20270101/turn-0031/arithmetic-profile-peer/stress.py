import sys,json,hashlib,math
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
import numpy as np
from scipy.integrate import quad
BASE=Path(__file__).resolve().parents[2];D=BASE/'cold_reflection_jan1';rng=np.random.default_rng(41372);C={}
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
ck('frozen_source',hashlib.sha256((D/'explicit_bounded_closed_pair_energy_sine_and_true_arithmetic_gap.md').read_bytes()).hexdigest()=='72a5eb48fb2350d8bed944bc735040052764f76181a1c2397d0a236defcca286')
for n in (1,2,3,7,23,41):
 for scale in (.01,.3,1,7,100):
  for rep in range(12):
   u=scale*rng.normal(size=n)
   if n>1 and rep%3==0:u[1]=u[0]
   x=u+.5
   m0=2*np.sum(1/(x-1j));m1=2*np.sum(1/(x-1-1j))
   b0=(m1-m0)/(m1-m0.conjugate());delta=.2-abs(b0)**2
   k=1/((u*u+.75)**2+1);b=1/(u*u+.75-1j)
   A=.5*np.sum((u[:,None]-u[None,:])**2*k[:,None]*k[None,:])
   pp=k/k.sum();var=np.dot(pp,u*u)-np.dot(pp,u)**2
   v=.8*var/((np.dot(pp,u*u)+.75)**2+1)
   ck('positive_pair_energy_true_Cauchy_ratio',abs(delta-.8*A/abs(b.sum())**2)<1e-10)
   ck('positive_variance_exact_even_at_collisions',abs(delta-v)<1e-10 and delta>=-1e-12)
# Genuine periodic cotangent at finite 41-adic base-site clock comparator with
# arbitrary correlated extra labels. One highlighted site extra, others ≥8 and mean D.
D0=41/5;L=2*np.pi*D0
for cells in (5,10,20,40):
 for rep in range(8):
  ms=np.full(cells,8);ms[rng.choice(cells,cells//5,replace=False)]+=1
  N=int(ms.sum()); sites=2*np.pi*np.arange(cells)/cells
  def delta(theta):
   m0=np.sum(ms/np.tan((N*(sites-theta)-1j)/(2*N)))/N
   m1=np.sum(ms/np.tan((N*(sites-theta)-1-1j)/(2*N)))/N
   return .2-abs((m1-m0)/(m1-m0.conjugate()))**2
  # Quadrature split each tooth, no independent multiplicity assumption.
  z=sum(quad(delta,2*np.pi*j/cells,2*np.pi*(j+1)/cells,epsabs=1e-11)[0] for j in range(cells))/(2*np.pi)
  ck('true_periodic_correlated_multiplicity_arithmetic_bound',0<=z<=.8*(41/40)/(6*D0**2)+1e-10)
# Independent direct Fourier kernel quadrature.
k=lambda u:1/((u*u+.75)**2+1)
ck('direct_kernel_integral',abs(2*quad(k,0,np.inf,epsabs=1e-11)[0]-2*np.pi/5)<1e-10)
ck('direct_second_kernel_integral',abs(2*quad(lambda u:u*u*k(u),0,np.inf,epsabs=1e-11)[0]-np.pi/2)<1e-10)
for s in (.05,.2,.7,1.,2.,3.):
 z=2*quad(k,0,np.inf,weight='cos',wvar=s,epsabs=1e-11)[0]
 ck('direct_oscillatory_Fourier_transform',abs(z-2*np.pi/5*np.exp(-s)*(np.cos(s/2)+2*np.sin(s/2)))<1e-9)
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':C},indent=2,sort_keys=True))
