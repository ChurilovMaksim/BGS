import numpy as np,json
from scipy.integrate import quad
rng=np.random.default_rng(20270102+1830)
tau=2*np.pi
counts={'clock_displacement_sum':0,'raw_count_measure':0,'positive_event':0,'secular_root':0,'small_phase_scale':0,'phase_density_envelope':0}
err={'displacement':0.,'raw_count':0.,'minimum_good_event_gap_over_phase':100.,'minimum_expected_gap_over_phase':100.,'poisson_scaled_minimum':100.}
def req(c,s):
 if not c:raise RuntimeError(s)
def roots(w,j,phi):
 n=w.shape[-1]
 w=np.asarray(w)
 if w.ndim==1:w=w[None,:]
 j=np.asarray(j)
 lo=np.zeros((len(w),len(j)));hi=lo+1
 target=1/np.tan(phi/2)
 bare=j[:,None]-np.arange(n)[None,:]
 for _ in range(52):
  t=(lo+hi)/2
  f=np.einsum('rn,rjn->rj',w,1/np.tan(np.pi*(bare[None,:,:]+t[:,:,None])/n))
  high=f>target
  lo=np.where(high,t,lo);hi=np.where(high,hi,t)
 return (lo+hi)/2
for n in (7,17,41):
 w=rng.exponential(size=(12,n));w/=w.sum(axis=1,keepdims=True)
 for phi in (.0003,.05,.6,2.,5.,tau-.01):
  t=roots(w,np.arange(n),phi)
  ee=np.max(abs(t.sum(axis=1)-n*phi/tau))
  req(ee<2e-10,('sum shifts',n,phi,ee));err['displacement']=max(err['displacement'],float(ee));counts['clock_displacement_sum']+=len(w)
  for tt in t:
   # Exact interval count: on each of the n gaps start at a split of [0,1] at its two adjacent reflected offsets.
   val=0.
   for j in range(n):
    k=(j+1)%n;parts=sorted((0.,float(tt[j]),float(tt[k]),1.))
    for a,b in zip(parts[:-1],parts[1:]):
     x=(a+b)/2
     num=int(tt[j]>=x)+int(tt[k]<x)
     if num!=1:val+=(b-a)/n
   exact=np.mean(abs(tt-np.roll(tt,-1)))
   ee=abs(val-exact);req(ee<1e-14,('raw count area',ee))
   err['raw_count']=max(err['raw_count'],float(ee));counts['raw_count_measure']+=n
for n in (17,41,97,257):
 # Directly sample weight box with independently normalized complementary mass.
 nrep=80;eta0=rng.uniform(1,2,size=nrep);eta1=rng.uniform(4,5,size=nrep)
 v=rng.exponential(size=(nrep,n-2));v/=v.sum(axis=1,keepdims=True)
 w=np.column_stack((eta0/n,eta1/n,v*(1-(eta0+eta1)/n)[:,None]))
 for phi in (1e-3,1e-4,1e-5):
  t=roots(w,[0,1],phi)
  delta=(t[:,1]-t[:,0])/phi
  # Finite check on the good event, verified directly by far field at zero and global derivative majorant.
  for i in range(nrep):
   ok=True
   for j in (0,1):
    l=np.array([k for k in range(n) if k!=j]);dl=np.minimum(abs(j-l),n-abs(j-l))
    R0=np.sum(w[i,l]/np.tan(np.pi*(j-l)/n))
    deriv=np.pi*n*np.sum(w[i,l]/dl**2)
    if abs(R0)+.5*deriv>30:ok=False
   if ok:
    req(t[i,0]<.5 and t[i,1]<.5 and delta[i]>.20,('conditioned gap',n,phi,i,delta[i]))
    err['minimum_good_event_gap_over_phase']=min(err['minimum_good_event_gap_over_phase'],float(delta[i]));counts['positive_event']+=1
  counts['secular_root']+=2*nrep
 # Unconditioned illustrative small phase linear scale.
 w=rng.exponential(size=(400,n));w/=w.sum(axis=1,keepdims=True)
 for phi in (.02,.005,.001):
  t=roots(w,[0,1],phi);v=np.mean(abs(t[:,0]-t[:,1]))/phi
  req(.06<v<.4,('unconditioned illustration',n,phi,v))
  err['minimum_expected_gap_over_phase']=min(err['minimum_expected_gap_over_phase'],float(v));counts['small_phase_scale']+=1
for eps in (1e-3,1e-4,1e-5,1e-6,1e-8,1e-10):
 q=1-2*eps
 def dens(t):return (1-q*q)/(tau*((1-q)**2+4*q*np.sin(t/2)**2))
 phi0=.1;lo=4*eps
 for t in np.geomspace(lo,phi0,30):
  val=dens(t)
  req(.1*eps/t**2<val<eps/t**2,('density',eps,t,val));counts['phase_density_envelope']+=1
 # Use logarithmic coordinate for stable quadrature at all scales.
 it=quad(lambda u:np.exp(2*u)*dens(np.exp(u)),np.log(lo),np.log(phi0),epsabs=1e-14)[0]
 scale=it/(eps*np.log(phi0/lo))
 req(.2<scale<1,('Poisson logarithm',eps,scale))
 err['poisson_scaled_minimum']=min(err['poisson_scaled_minimum'],float(scale));counts['phase_density_envelope']+=1
print(json.dumps({'counts':counts,'max_error_or_minimum':err},sort_keys=True))
