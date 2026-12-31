import numpy as np,itertools, math,json
from collections import defaultdict
rng=np.random.default_rng(20261231);checks=defaultdict(int);errs=defaultdict(float)
def chk(key,e,tol=3e-10):
 e=float(abs(e));checks[key]+=1;errs[key]=max(errs[key],e)
 if e>tol:raise AssertionError((key,e,tol))
def unitary(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
for n in (2,3,5):
 for q in (2,3,4):
  U=unitary(n)
  for eps in (0,1e-4,.03):
   Bs=[]; perturb=[rng.normal(size=n) for _ in range(q)];mu=np.mean(perturb,axis=0)
   for a in range(q):Bs.append(np.diag((1+eps*(perturb[a]-mu))/q))
   blocks=[unitary(n)@np.diag(np.sqrt(np.diag(B))) for B in Bs];J=np.vstack(blocks);K=J@U@J.conj().T
   chk('tight_augmented_frame',np.linalg.norm(J.conj().T@J-np.eye(n)))
   for _ in range(5):
    V=rng.uniform(0,1,(q,q))*np.exp(1j*rng.uniform(0,2*np.pi,(q,q))); Vfull=np.kron(V,np.ones((n,n)));KV=K*Vfull
    G=np.block([[V[a,b]*Bs[a]@U for b in range(q)] for a in range(q)])
    G0=np.kron(V/q,U);D=np.block([[q*Bs[a] if a==b else np.zeros((n,n)) for b in range(q)] for a in range(q)])
    chk('block_orientation',np.linalg.norm(G-D@G0))
    w=.8*np.exp(1j*rng.uniform(0,2*np.pi));chk('exact_sylvester',np.linalg.det(np.eye(q*n)-w*KV)-np.linalg.det(np.eye(q*n)-w*G))
    for j in (1,2,3,4):chk('kronecker_trace_log',np.trace(np.linalg.matrix_power(G0,j))-np.trace(np.linalg.matrix_power(V/q,j))*np.trace(np.linalg.matrix_power(U,j)))
    if eps==0:chk('exact_color_comparator',np.linalg.det(np.eye(q*n)-w*KV)-np.linalg.det(np.eye(q*n)-w*G0))
    if eps>0 and np.linalg.norm(G-np.block([[V[a,b]*Bs[b]@U for b in range(q)] for a in range(q)]))>1e-7:checks['wrong_block_orientation_rejected']+=1
   V=q*np.roll(np.eye(q),1,axis=0);G0=np.kron(V/q,U);w=.83*np.exp(.3j)
   chk('single_cycle_color_decimation',np.linalg.det(np.eye(q*n)-w*G0)-np.linalg.det(np.eye(n)-w**q*np.linalg.matrix_power(U,q)))
# Soft color lift: same color per visit differs from choosing edge colors independently.
for n in (2,3):
 d=n*n;q=3;U=unitary(n);J=np.exp(2j*np.pi*np.arange(d)[:,None]*np.arange(n)[None,:]/d)/np.sqrt(d)
 for _ in range(20):
  a=rng.uniform(size=(d,q));a/=a.sum(axis=1,keepdims=True)
  blocks=[np.sqrt(a[:,c,None])*J for c in range(q)];Jp=np.vstack(blocks);Kp=Jp@U@Jp.conj().T
  Bs=[J.conj().T@np.diag(a[:,c])@J for c in range(q)]; V=rng.uniform(size=(q,q))*np.exp(1j*rng.uniform(0,2*np.pi,(q,q)))
  G=np.block([[V[i,j]*Bs[i]@U for j in range(q)] for i in range(q)]);KV=Kp*np.kron(V,np.ones((d,d)));w=.7*np.exp(.22j)
  chk('soft_augmented_exact',np.linalg.det(np.eye(q*d)-w*KV)-np.linalg.det(np.eye(q*n)-w*G))
  K=J@U@J.conj().T; wrong=K*(a@V@a.T)
  if abs(np.linalg.det(np.eye(d)-w*wrong)-np.linalg.det(np.eye(q*d)-w*KV))>1e-7:checks['independent_edge_soft_rejected']+=1
# Exact directed color-cycle balance and profile sensitivity
for q in range(2,5):
 for m in range(1,7):
  profiles=defaultdict(int)
  for walk in itertools.product(range(q),repeat=m):
   mat=np.zeros((q,q),int)
   for a,b in zip(walk[1:]+walk[:1],walk):mat[a,b]+=1
   assert np.array_equal(mat.sum(axis=0),mat.sum(axis=1));checks['balanced_cycle_profile']+=1
   profiles[tuple(mat.ravel())]+=1
  assert sum(profiles.values())==q**m;checks['closed_color_walk_mass']+=1
print(json.dumps({'checks':dict(checks),'maximum_error':dict(errs),'scope':'bounded numerical/algebraic transition factorization and adverse soft-edge/profile controls'},indent=2,sort_keys=True))
