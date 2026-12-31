import json, math
import numpy as np
rng=np.random.default_rng(20261231)
def req(t,msg):
 if not t: raise RuntimeError(msg)
def ent(p):
 p=np.array(p,float); p=p[p>0];return float(-np.sum(p*np.log(p)))
def h2(x): return ent([x,1-x])
def unitary(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q@np.diag(np.diag(r)/np.maximum(abs(np.diag(r)),1e-300))
worst_ensemble=0.; worst_bound=0.
for _ in range(150):
 d=int(rng.integers(5,13));r=int(rng.integers(1,d)); m=d+int(rng.integers(2,10));
 J=unitary(m)[:,:d];P=np.diag([1]*r+[0]*(d-r));F=unitary(d);Fcomp=F[:r,:r];a,_,b=np.linalg.svd(Fcomp);V=a@b; W=np.exp(2j*np.pi*rng.random(m));K=V.conj().T@J.conj().T[:r,:]-J.conj().T[:r,:]*W.conj()[None,:];
 weights=np.sum(abs(J[:,:r])**2,axis=1)/r
 lhs=0.
 for z in range(m):
  p=weights[z]
  if p==0:continue
  v=J[z,:r].conj()/math.sqrt(p*r)
  lhs+=p*np.linalg.norm(V.conj().T@v-W[z].conj()*v)**2
 rhs=np.linalg.norm(K,'fro')**2/r
 worst_ensemble=max(worst_ensemble,abs(lhs-rhs));req(abs(lhs-rhs)<2e-12,'ensemble')
 A=V.conj().T@J.conj().T[:r,:]-F.conj().T[:r,:]@J.conj().T
 B=F.conj().T[:r,:]@J.conj().T-J.conj().T[:r,:]*W.conj()[None,:]
 bound=(np.linalg.norm(A,2)+np.linalg.norm(B,2))**2
 worst_bound=max(worst_bound,rhs-bound);req(rhs<=bound+2e-12,'rank bound')
# Exhaust all integer couplings of an asymmetric 3-support law on Z/5.
counts=[1,2,4];N=sum(counts); support=[0,1,2]
mu=np.array([1,2,4,0,0])/N
req(min(abs(np.fft.fft(mu)[1:]))>0,'nonzero characters')
req(all(not np.allclose(mu,np.roll(mu[np.mod(-np.arange(5),5)],b)) for b in range(5)),'no reflection')
def tables(rows,cols):
 if len(rows)==1:
  if sum(cols)==rows[0]:yield [cols]
  return
 def head(total, caps, acc):
  if len(caps)==1:
   if 0<=total<=caps[0]:yield acc+[total]
   return
  for x in range(min(total,caps[0])+1):yield from head(total-x,caps[1:],acc+[x])
 for row in head(rows[0],cols,[]):
  rem=[x-y for x,y in zip(cols,row)]
  for tail in tables(rows[1:],rem):yield [row]+tail
infos=[]
for T in tables(counts,counts):
 j=np.zeros((5,5))
 for a,x in enumerate(support):
  for b,y in enumerate(support):j[x,(x+y)%5]+=T[a][b]/N
 infos.append(ent(j.sum(axis=1))+ent(j.sum(axis=0))-ent(j))
req(min(infos)>0,'uniform finite one-date gap')
# Correlated strings and independently chosen decoder noise. Classical chain inequality.
min_slack=1e10
for _ in range(150):
 a=int(rng.integers(2,5));M=int(rng.integers(2,5));D=a**M
 p=rng.dirichlet(np.ones(D)*.3); cond=rng.dirichlet(np.ones(D)*.3,size=D);joint=p[:,None]*cond
 I=ent(p)+ent(joint.sum(axis=0))-ent(joint)
 total=0.;Hletters=0.; labels=np.array(np.unravel_index(np.arange(D),(a,)*M)).T
 for j in range(M):
  q=np.zeros((a,a))
  np.add.at(q,(labels[:,j,None],labels[None,:,j]),joint)
  Hletters+=ent(q.sum(axis=1));total+=ent(q.sum(axis=1))+ent(q.sum(axis=0))-ent(q)
 slack=I-(total-(Hletters-ent(p)));min_slack=min(min_slack,slack);req(slack>=-1e-11,'correlated chain')
print(json.dumps(dict(ensemble_cases=150,ensemble_max_abs_error=worst_ensemble,rank_upper_cases=150,rank_upper_max_signed_slack=worst_bound,asymmetric_integer_couplings=len(infos),asymmetric_min_information_nats=min(infos),correlated_chain_cases=150,minimum_chain_slack=min_slack),indent=2))
