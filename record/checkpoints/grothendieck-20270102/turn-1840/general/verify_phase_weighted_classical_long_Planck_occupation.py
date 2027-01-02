#!/usr/bin/env python3
"""Finite controls: family recurrence, block mixing, exact coherent frame, affine hit moments."""
import json, math
import numpy as np
rng=np.random.default_rng(20270102)
counts={}; maxerr={}
def equal(k,x,y,tol=4e-9):
    counts[k]=counts.get(k,0)+1;err=float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
    maxerr[k]=max(maxerr.get(k,0),err)
    if not np.allclose(x,y,atol=tol,rtol=tol):raise RuntimeError((k,err))
def upper(k,x,y,tol=4e-9):
    counts[k]=counts.get(k,0)+1;maxerr[k]=max(maxerr.get(k,0),float(np.max(np.asarray(x)-np.asarray(y))))
    if np.any(np.asarray(x)>np.asarray(y)+tol):raise RuntimeError((k,x,y))
# Exact 1D affine expanding leaf segment family; density divided by λ^d.
for trial in range(48):
    delta=rng.uniform(.002,.08); l=max(0.,rng.uniform(.1,.8)); h=l+delta
    fam=[(l,h,1.)]; c=3
    for gap in rng.integers(0,5,size=4):
      W0=delta*sum(w for l,h,w in fam)
      scale=c**int(gap); target=rng.uniform(.1,.8); a,b=target,target+delta
      nxt=[]
      for l,h,w in fam:
        ll,hh=l*scale,h*scale
        for z in range(math.floor(ll),math.floor(hh)+1):
          x=max(ll,z+a);y=min(hh,z+b)
          if y>x:nxt.append((x-z,y-z,w/scale))
      W1=delta*sum(w for l,h,w in nxt)
      upper("density_family_recurrence",W1,4*(delta+1/scale)*W0)
      mass=sum((h-l)*w for l,h,w in nxt)
      upper("density_family_mass",mass,W1+1e-12)
      fam=nxt
# Arbitrary bounded past/future blocks for finite Markov conditional mixing.
for nstates in [2,3,4]:
  for trial in range(10):
    M=rng.random((nstates,nstates))+.15;P=M/M.sum(axis=1,keepdims=True)
    vals,V=np.linalg.eig(P.T);j=np.argmin(abs(vals-1));pi=np.real(V[:,j]);pi/=pi.sum()
    # arbitrary nonnegative path observation reduced to last-state weighted mass,
    # arbitrary future observation reduced to its first-state conditional mean.
    alpha=pi.copy()
    for _ in range(20):
      mask=rng.random((nstates,nstates));alpha=alpha@(P*mask)
    beta=np.ones(nstates)
    for _ in range(10):beta=(P*rng.random((nstates,nstates)))@beta
    for gap in [0,1,3,7]:
      Pg=np.linalg.matrix_power(P,gap)
      err=abs(alpha@Pg@beta-alpha.sum()*(pi@beta))
      TV=np.max(np.sum(abs(Pg-pi),axis=1))
      upper("arbitrary_block_mixing",err,TV)
# Exact discrete Weyl coherent resolution, doubled quantum mark and coherent density.
for N in [3,5,7,9]:
  j=np.arange(N); I=np.eye(N); psi=rng.normal(size=N)+1j*rng.normal(size=N);psi/=np.linalg.norm(psi)
  states=[]; labels=[]
  for a in range(N):
    for b in range(N):
      states.append(np.exp(2j*np.pi*b*j/N)*np.roll(psi,a));labels.append((a,b))
  states=np.column_stack(states); equal("coherent_resolution",states@states.conj().T,N*I)
  U,R=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))
  am=states.conj().T@U@states
  H=N*abs(am)**2
  equal("Husimi_marginal_x",H.mean(axis=1),np.ones(N*N))
  equal("Husimi_marginal_y",H.mean(axis=0),np.ones(N*N))
  upper("unitary_Husimi_density",H.max(),N)
  Z=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));Z/=np.linalg.norm(Z,'fro')
  Hz=N*N*abs(states.conj().T@Z@states)**2
  equal("arbitrary_Husimi_total",Hz.mean(),1.)
  upper("arbitrary_Husimi_density",Hz.max(),N*N)
  # relative mark covariance diagonal in normalized Weyl vector basis.
  G=np.zeros((N*N,N*N),complex)
  for c,(a,b) in enumerate(labels):
    for d,(e,f) in enumerate(labels):
      dr=np.array([(e-a+N//2)%N-N//2,(f-b+N//2)%N-N//2],float)
      mark=math.exp(-np.pi*np.sum(dr**2)/N)
      v=np.kron(states[:,c],states[:,d].conj())
      G+=mark*np.outer(v,v.conj())/N**2
  ws=[]
  for a,b in labels:
    W=np.diag(np.exp(2j*np.pi*b*j/N))@np.roll(I,a,axis=0)
    ws.append(W.reshape(-1)/np.sqrt(N))
  B=np.column_stack(ws); diag=B.conj().T@G@B
  equal("relative_mark_Weyl_diagonal",diag,np.diag(np.diag(diag)))
  # trace expectation of cell quantization matches coherent density integral.
  v=U.reshape(-1)/np.sqrt(N)
  expected=0.
  for c,(a,b) in enumerate(labels):
    for d,(e,f) in enumerate(labels):
      dr=np.array([(e-a+N//2)%N-N//2,(f-b+N//2)%N-N//2],float)
      expected+=math.exp(-np.pi*np.sum(dr**2)/N)*H[c,d]/N**4
  equal("Husimi_mark_identity",np.vdot(v,G@v).real,expected)
# Exact finite integer affine torus simulation of doubled relative hit count.
rows=[]
for N in [101,251,501,1001]:
  modulus=1000003; H=N; points=rng.integers(0,modulus,size=(12000,2),dtype=np.int64)
  visits=np.zeros(len(points),dtype=np.int64)
  for d in range(H):
    points=(points@np.array([[3,2],[4,3]],dtype=np.int64))%modulus
    rel=(points+modulus//2)%modulus-modulus//2
    visits+=(np.sum(rel.astype(float)**2,axis=1)<=modulus**2/N)
  moments=[float(np.mean(visits.astype(float)**p)) for p in range(1,8)]
  for p,mp in enumerate(moments,1):upper("affine_hit_factorial",mp,math.factorial(p)*8**p)
  rows.append({"N":N,"mean":moments[0],"moment_2":moments[1],"moment_7":moments[6],"max_hits":int(visits.max())})
print(json.dumps({"checks":counts,"maxerr":maxerr,"affine_visit_controls":rows},indent=2))
