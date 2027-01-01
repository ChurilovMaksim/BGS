if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from pathlib import Path
import numpy as np,hashlib
p=Path(__file__).resolve().parents[2]/'root_bott/general_isospectral_two_port_loop_cross_resolvent_identity.md'
sha=hashlib.sha256(p.read_bytes()).hexdigest();assert sha=='92d7f1bbe381f5bed3f7ca4d347766a20e488c7ab126a5545b849dcef1b4882f'
rng=np.random.default_rng(411)
def adj(a):return a.conj().T
def unit(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q
def vec(n):
    x=rng.normal(size=n)+1j*rng.normal(size=n);return x/np.linalg.norm(x)
ncase=loop=0
for n in (2,3,7,17,41):
  U=unit(n)
  for a,b in [(vec(n),vec(n)) for i in range(5)]+[(vec(n),)*2]+[(vec(n),None)]:
    if b is None:b=U@a
    V=np.c_[a,b];C=adj(V)@V
    for z in (.1,.8j,.9*np.exp(.71j)):
      G=adj(V)@np.linalg.solve(np.eye(n)-z*U,V);F=G-C
      for phase in (.83,1.56,2.77):
        eta=np.exp(1j*phase);alpha=eta-1;gamma=1/eta-1;K=np.array([[alpha,alpha*gamma*C[0,1]],[0,gamma]])
        S=(np.eye(n)+alpha*np.outer(a,a.conj()))@(np.eye(n)+gamma*np.outer(b,b.conj()))
        expr=1-alpha*F[0,0]-gamma*F[1,1]+alpha*gamma*(np.linalg.det(F)-C[0,1]*F[1,0])
        assert abs(np.linalg.det(np.eye(2)-K@F)-expr)<1e-8
        assert abs(np.linalg.det(np.eye(n)-z*S@U)/np.linalg.det(np.eye(n)-z*U)-expr)<1e-7
        ncase+=1
  v=vec(n)
  cols=np.column_stack([np.linalg.matrix_power(U,j)@v for j in range(n)])
  for r in range(1,min(n,7)):
    M=cols[:,1:r]
    proj=np.zeros((n,n),complex) if r==1 else np.linalg.qr(M)[0]@adj(np.linalg.qr(M)[0])
    a=(np.eye(n)-proj)@cols[:,0];a/=np.linalg.norm(a)
    b=(np.eye(n)-proj)@cols[:,r];b/=np.linalg.norm(b)
    V=np.c_[a,b];c=np.vdot(a,b)
    for z in (.2,.7j,.91*np.exp(1.13j)):
      G=adj(V)@np.linalg.solve(np.eye(n)-z*U,V)
      assert abs(G[0,0]-G[1,1])<1e-7
      assert abs(G[0,1]*(G[1,0]-c.conjugate())-G[0,0]*(G[0,0]-1))<1e-6
      assert max(abs(G[0,1]),abs(G[1,0]-c.conjugate()))+1e-8>=np.sqrt(abs(G[0,0]-1)/2)
      loop+=1
print(f"{sha}; {ncase} determinant identities, {loop} genuine Krylov cross-law controls PASS")
