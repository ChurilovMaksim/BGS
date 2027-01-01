import numpy as np, json
from scipy.optimize import brentq
rng=np.random.default_rng(9071)
results=[]
for N in (31,101,301):
 for species in ('clock','random','vacuum','clumped'):
  if species=='clock': old=np.arange(N)*2*np.pi/N
  elif species=='random': old=np.sort(rng.uniform(0,2*np.pi,N))
  elif species=='vacuum': old=np.linspace(0,.1,N)
  else: old=np.repeat(np.linspace(0,4.0,5),N//5);old=np.r_[old,np.full(N-len(old),5.0)]
  v,m=np.unique(old,return_counts=True)
  marks=rng.dirichlet(np.ones(N)); mass=np.add.reduceat(marks,np.r_[0,np.cumsum(m)[:-1]])
  h=.371
  new=list(np.repeat(v,m-1))
  for i,lo in enumerate(v):
    hi=(v[(i+1)%len(v)] if i+1<len(v) else v[0]+2*np.pi)
    f=lambda t:np.sum(mass/np.tan((t-v)/2))-h
    new.append(brentq(f,lo+1e-12,hi-1e-12)% (2*np.pi))
  new=np.array(sorted(new)); assert len(new)==N
  origins=(np.arange(18000)+.25)*2*np.pi/18000
  dist=lambda x: np.abs((origins[:,None]-x[None,:]+np.pi)%(2*np.pi)-np.pi)*N
  X,Y=dist(old),dist(new)
  for L,R in ((2,12),(4,30),(6,60)):
    if R>=np.pi*N: continue
    E=(X.min(axis=1)>R)
    both=np.mean(E & (Y.min(axis=1)<=L))
    assert both <= L/(R-L)+2e-3
    # exact aligned product, direct tail truncation
    def Q(D):
      factors=(np.cosh(.6/N)-np.cos(D/N))/(np.cosh(1.7/N)-np.cos(D/N))
      full=np.prod(factors,axis=1); short=np.prod(np.where(D<=L,factors,1),axis=1)
      return full,short
    y,ys=Q(Y); x,xs=Q(X)
    err=np.mean(E*(1-y)); tail=np.mean(ys-y)
    assert err <= tail+both+1e-12
    assert err <= 8/R  # loose explicit finite Poisson-weight constant for these probes
    assert np.mean(E*(1-x)) <= np.mean(xs-x)+1e-12
    # direct universal Poisson estimate, here loose analytic C from denominator.
    assert tail <= 2/L and np.mean(xs-x)<=2/L
    results.append(dict(N=N,species=species,L=L,R=R,empty=np.mean(E),joint=both,interlace_bound=L/(R-L),tail=tail,empty_reflected_error=err))
with open('verify_empty_component_localization.json','w') as f:json.dump({'status':'PASS','cases':results,'count':len(results)},f,indent=2)
