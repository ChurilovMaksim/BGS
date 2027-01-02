import json, math
import numpy as np

def require(c):
    if not c:raise RuntimeError('check failed')

def unitary(rng,n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))); d=np.diag(r);return q*(d/np.abs(d)).conj()

def norm(a): return np.linalg.svd(a,compute_uv=False)[0]

rng=np.random.default_rng(4137); cases=0; maxerr=0.; minratio=1e6
for n in (2,3,5,8):
 for J in (1,2,5,15,40):
  for trial in range(10):
   cs=[];vs=[]; hard=np.eye(n,dtype=complex)
   for i in range(J):
    q=unitary(rng,n); c=q@np.diag(rng.uniform(size=n))@q.conj().T
    if trial%3==0: c=q@np.diag(np.arange(n)%2)@q.conj().T
    v=unitary(rng,n);cs.append(c);vs.append(v);hard=c@v@hard
   rho=norm(hard)
   if rho>1-1e-10:continue
   for p in (1e-4,0.01,0.2,0.5,0.9,1.):
    for theta in (0.,0.3,1.5,math.pi):
     soft=np.eye(n,dtype=complex)
     for c,v in zip(cs,vs): soft=((1-p)*np.eye(n)+p*np.exp(1j*theta)*c)@v@soft
     s=min(1.,norm(soft)); margin=rho+(1-p)*math.sqrt(max(0.,1-s*s)/p)-s
     require(margin>=-1e-9); require(1-s+1e-9>=p*(1-rho)**2/8)
     maxerr=max(maxerr,-margin);minratio=min(minratio,(1-s)/(p*(1-rho)**2/8));cases+=1
   # Variable angle, variable strength theorem
   ps=rng.uniform(0.001,1,size=J);angles=rng.uniform(-math.pi,math.pi,size=J);soft=np.eye(n,dtype=complex)
   for p,theta,c,v in zip(ps,angles,cs,vs):soft=((1-p)*np.eye(n)+p*np.exp(1j*theta)*c)@v@soft
   s=min(1.,norm(soft));require(1-s+1e-9>=min(ps)*(1-rho)**2/8);cases+=1
print(json.dumps({'matrix_checks':cases,'max_violation':maxerr,'minimum_ratio_to_conservative_gap':minratio,'scope':'noncommuting complex finite matrices only; analytic Hilbert-space proof separate'},sort_keys=True))
