import numpy as np,json
rng=np.random.default_rng(20270102)
counts=dict(orbit_Loewner=0,negative_mass=0,canonical_entry=0,trace_frame=0,weighted_gram=0)
worst=dict(loewner=0.,negative=0.,weighted=0.)
for N in (36,64,100,144):
 k=np.arange(-int(.5*np.sqrt(N)),int(.5*np.sqrt(N))+1)
 K=np.array(np.meshgrid(k,k)).reshape(2,-1).T;M=len(K)
 grid=np.arange(48)/48;pts=np.array(np.meshgrid(grid,grid)).reshape(2,-1).T
 Q=np.zeros((len(pts),2,2))
 Q[:,0,0]=.4+.2*np.sin(2*np.pi*pts[:,0]);Q[:,1,1]=-.4+.2*np.cos(2*np.pi*pts[:,1])
 Q[:,0,1]=.15*np.sin(2*np.pi*(pts[:,0]+pts[:,1]));Q[:,1,0]=Q[:,0,1]
 xi=K/np.sqrt(N);G=np.exp(-np.pi*np.sum(xi**2,axis=1)/2)
 phase=2*np.pi*pts@K.T-np.pi*np.einsum('ki,xij,kj->xk',xi,Q,xi)
 A=np.exp(1j*phase)*G[None,:]/np.sqrt(len(pts))
 D=A.conj().T@A
 defect=max(0.,np.linalg.eigvalsh(D)[-1]-1)
 worst['weighted']=max(worst['weighted'],defect)
 if defect>10/np.sqrt(N):raise RuntimeError('weighted')
 counts['weighted_gram']+=M*M
 for rep in range(10):
  # Exact finite root grouping, synthetic histories only.
  num=3*N
  pts=rng.uniform(0,1,(num,2));F=np.exp(2j*np.pi*pts@K.T)*G[None,:]
  # repeated geometric group labels, invariant scalar amplitude within each group
  sizes=[];left=num
  while left:
   d=min(left,int(rng.integers(1,N+1)));sizes.append(d);left-=d
  betag=(rng.normal(size=len(sizes))+1j*rng.normal(size=len(sizes)))/10
  beta=np.repeat(betag,sizes);beta/=np.linalg.norm(beta)
  Do=F.T@np.diag(abs(beta)**2)@F.conj()
  B=[];offset=0
  for d in sizes:
   B.append(np.sum(beta[offset:offset+d,None]*F[offset:offset+d],axis=0));offset+=d
  B=np.array(B)
  Dg=B.T@B.conj();m=max(sizes)
  val=np.linalg.eigvalsh(m*Do-Dg)[0]
  if val < -1e-8:raise RuntimeError('loewner')
  worst['loewner']=max(worst['loewner'],-float(val));counts['orbit_Loewner']+=1
  l=np.sum(B,axis=0);R=np.outer(l,l.conj())-Dg
  ev=np.linalg.eigvalsh(R);neg=-sum(ev[ev<0])
  lb=np.trace(Dg).real-np.linalg.eigvalsh(Dg)[-1]
  if neg<lb-1e-8:raise RuntimeError('negative mass')
  worst['negative']=max(worst['negative'],float(lb-neg));counts['negative_mass']+=1
  z=np.flatnonzero(np.all(K==0,axis=1))[0]
  val2=abs(sum(beta))**2-sum(d*d*abs(beta[sum(sizes[:j])])**2 for j,d in enumerate(sizes))
  if abs(R[z,z]-val2)>1e-8:raise RuntimeError('canonical')
  counts['canonical_entry']+=1
  if abs(np.trace(Dg).real-np.sum(abs(B)**2))>1e-8:raise RuntimeError('trace')
  counts['trace_frame']+=1
print(json.dumps({'counts':counts,'max_error':{k:round(v,12) for k,v in worst.items()}},sort_keys=True))
