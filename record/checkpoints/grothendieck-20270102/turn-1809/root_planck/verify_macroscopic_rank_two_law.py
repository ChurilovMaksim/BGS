import numpy as np, json
rng=np.random.default_rng(20270102+1808)
counts=dict(exact_rank2=0, perturbation=0, adverse_large=0)
worst=dict(exact=0.,perturb=0.,stable=0.)
for d in (2,3,7,23):
 for t in (0.25,1.,1.75):
  for A in (0.,1e-8,.1,1.,20.,1e4):
   for B in (0.,1e-8,.2,2.,30.,1e4):
    q=np.zeros(d,complex);q[0]=np.sqrt(A)*np.exp(1j*.73)
    v=rng.normal(size=d-1)+1j*rng.normal(size=d-1);q[1:]=np.sqrt(B)*v/np.linalg.norm(v)
    e=np.eye(d)[:,0]
    M=np.outer(q,q.conj())-t*np.outer(e,e)
    delta=A+B-t
    root=np.hypot(delta,2*np.sqrt(t*B))
    lminus=-(2*t*B)/(root+delta) if delta>0 else (delta-root)/2
    exact=np.linalg.eigvalsh(M)[0]
    err=abs(exact-lminus)
    if err>1e-8: raise RuntimeError(('rank2',d,t,A,B,err))
    worst['exact']=max(worst['exact'],float(err));counts['exact_rank2']+=1
    # Positive covariance of microscopic trace 1 plus a perturbed macro mode.
    u=rng.normal(size=d)+1j*rng.normal(size=d);u-=e*np.vdot(e,u);u/=np.linalg.norm(u)
    eps=.002
    em=(e+eps*u)/np.sqrt(1+eps**2)
    D=t*np.outer(em,em.conj())+np.eye(d)/d
    R=np.outer(q,q.conj())-D;ev=np.linalg.eigvalsh(R)
    neg=-ev[ev<0].sum()
    deviation=abs(neg-(1-lminus))
    bound=np.linalg.norm(D-t*np.outer(e,e),ord=2)
    if deviation>bound+1e-8 or np.count_nonzero(ev>1e-8)>1:raise RuntimeError('Weyl')
    worst['perturb']=max(worst['perturb'],float(deviation-bound));counts['perturbation']+=1
for B in (0.,1e-9,1.,1e9,1e15,1e30):
 for A in (1e20,1e40,1e80):
  t=1.75;delta=A+B-t;root=np.hypot(delta,2*np.sqrt(t*B))
  lminus=-2*t*B/(root+delta)
  if not (-t<=lminus<=0) or not np.isfinite(lminus):raise RuntimeError('stable adverse')
  if B>0 and lminus==0:raise RuntimeError('spurious cancellation')
  counts['adverse_large']+=1
print(json.dumps(dict(counts=counts,max_errors=worst),sort_keys=True))
