import sys
if sys.flags.optimize: raise RuntimeError("Verification requires assertions")
import json,math
import numpy as np
from scipy.integrate import quad
from pathlib import Path
D=Path(__file__).parent
rgen=np.random.default_rng(719062)
counts={}; errors={}
def rec(n,ok):counts[n]=counts.get(n,0)+1;assert ok,n
def update(n,v):errors[n]=max(float(v),errors.get(n,0))
# Herglotz positivity + mean-real analytic identities for strongly clumped spectra.
for N in (1,7,67,211):
 roots=np.r_[np.zeros(N//2+1),rgen.uniform(0,1,N-(N//2+1))];r=np.exp(-2*np.pi/N)
 for L in (.1,.5,1,2,7,20):
  H=lambda x:np.mean((1+r*np.exp(2j*np.pi*(x-roots)))/(1-r*np.exp(2j*np.pi*(x-roots))))
  a,b=quad(lambda x:np.real(H(x)/(H(x)+L)),0,1,epsabs=1e-10,limit=2500,points=np.r_[0,np.unique(roots),1]);e=abs(a-1/(1+L));rec('Herglotz_anchor_mean',e<3e-9);update('Herglotz_anchor_mean',e)
  for v in np.linspace(0,1,71,endpoint=False):
   h=H(v);rec('Herglotz_markov_implication',np.real(h/(h+L))>=0 and (abs(h)<L or np.real(h/(h+L))>=.5-1e-12))
# Direct shifted-anchor compensation.  Near N/2 tails remain bounded by d^-2, not merely fixed-x asymptotics.
for N in (10,30,100,1000,10000):
 t=np.linspace(3,N/2,80) if N>6 else np.linspace(1,N/2,80)
 f=lambda w:(np.pi/N)/np.tan(np.pi*w/N)
 k=np.real(f(1j-t));
 for z in (.1+.4j,.7+1.6j,.1-.8j,-.7,.35):
  s=(t*t)*abs(f(z-t)-k);rec('cot_compensation_symmetric_period',max(s)<8);update('cot_compensation_symmetric_period',max(s));
# Bounded signed current transport tail. Use alternating multiplicity/interlacing pairs and adversarial current steps,
# preserving duplicate old labels and letting phase-specific roots cluster near either endpoint.
for N in (10,25,100,333,1001):
 for mode in ('uniform','two_clusters','duplicates'):
  if mode=='uniform':x=np.sort(rgen.uniform(0,N,N))
  elif mode=='two_clusters':x=np.sort((np.r_[rgen.normal(.4,.1,N//2),rgen.normal(.85,.05,N-N//2)]*N)%N)
  else:x=np.sort(rgen.choice(np.linspace(0,N,20,endpoint=False),N))
  for _ in range(10):
   y=x+rgen.uniform(0,1,N)*(np.r_[x[1:],x[0]+N]-x);shift=rgen.uniform(0,N);x1=(x-shift+N/2)%N-N/2;y1=(y-shift+N/2)%N-N/2;
   b=lambda t:np.real((np.pi/N)/np.tan(np.pi*(1j-t)/N))
   for R in [1,2,3,math.sqrt(N),N/3]:
    tx=x1[abs(x1)>R];ty=y1[abs(y1)>R];d=abs(b(tx).sum()-b(ty).sum());rec('bounded_current_far_gauge_tail',d*R<12);update('bounded_current_far_gauge_tail_scaled',d*R)
# Vacuum counterexample: an arbitrary one-tooth spectrum has empty local weak law but escaped real tag.
for N in (20,100,1000,10000):
 for u in (.11,.26,.45,.62,.9):
  B=np.real(np.pi/np.tan(np.pi*(1j/N-u)));lim= -np.pi/math.tan(np.pi*u);delta=abs(B-lim);rec('vacuum_nontrivial_gauge',delta<10000/N**2 and abs(lim)>.2);update('vacuum_cauchy_error_N_squared',N*N*delta)
# Positive products separate point laws through exponential/Cauchy tests (exact finite identity-limit diagnostic only).
x=np.r_[-5.23,-1.7,-1.7,-.02,.75,2.4,6.1];
for m in (50,100,1000,10000):
 for a,b,t in ((-.7,.8,.2),(.23,1.3,1.2),(1.3,.7,.5)):
  q=(x-a)**2+b*b;target=-t*np.sum(1/q);approx=m*np.sum(np.log1p(-t/m/q));delta=abs(target-approx);rec('positive_ratio_to_cauchy_laplace',delta<5/m);update('ratio_approximation_scaled',delta*m)
receipt={'counts':counts,'errors':errors,'status':'PASS','scope':'Finite algebra and numerical sanity checks, not independent proof of analytic limits or native spectral statistics.'};print(json.dumps(receipt,sort_keys=True,indent=2));
