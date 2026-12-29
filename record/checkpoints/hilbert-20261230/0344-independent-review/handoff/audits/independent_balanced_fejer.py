"""Independent direct physical-index, Fejer and Abel checks; not an asymptotic test."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import itertools, math, json, numpy as np
rng=np.random.default_rng(95263);count=abel=fejer=0
for n in (2,3,4):
 q,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
 z=np.exp(1j*rng.uniform(-np.pi,np.pi,size=n))
 u=(q*z)@q.conj().T
 P=np.outer(np.eye(n).reshape(-1),np.eye(n).reshape(-1)).reshape(n,n,n,n)/n
 for k in range(1,5):
  sig=tuple((j+1)%k for j in range(k))
  for seq in itertools.permutations(range(1,k)):
   order=(0,)+seq;tau=tuple(order[(order.index(i)+1)%k] for i in range(k))
   for rep in range(5):
    g=rng.integers(0,7,k);h=rng.integers(0,7,k)
    ops=[]
    for i in range(k):
     # output/inputs of a Bell block, and outgoing columns of the two gap matrices.
     ops.extend([P,[4*i,4*i+1,4*i+2,4*i+3],np.linalg.matrix_power(u,int(g[i])),[4*sig[i]+2,4*i],np.linalg.matrix_power(u.conj(),int(h[i])),[4*tau[i]+3,4*i+1]])
    raw=np.einsum(*ops,[],optimize=True)
    rhs=n**(-k);have=set()
    for i in range(k):
     if i not in have:
      d=0
      while i not in have:
       have.add(i);d+=int(g[i]-h[i]);i=sig.index(tau[i])
      rhs*=np.sum(z**d)
    assert abs(raw-rhs)<2e-11
    count+=1
 for L in range(1,25):
  kern=abs(sum((z[:,None]*z[None,:].conj())**p for p in range(L)))**2
  lhs=kern.sum()/n**2
  tri=sum((L-abs(d))*abs(sum(z**d))**2 for d in range(1-L,L))/n**2
  assert abs(lhs-tri)<1e-10 and lhs>=L*L/n-1e-10
  fejer+=1
 for r in (1,3,8):
  for x in (.12,.28,.41):
   ds=np.arange(1,130)
   p2=np.abs((z[:,None]**ds).sum(axis=0))**2
   mu=np.sum(x**ds*p2)/n**2
   a=2*x**(2*r)*mu/((1-x)*n)**2
   b=sum(x**m*(2*np.sum(np.maximum(0,m-2*r+1-ds)*p2)/n**2) for m in range(2*r,130))/n**2
   assert abs(a-b)<2e-12
   abel+=1
print(json.dumps(dict(direct_nondiagonal_tensor_sewings=count,fejer=fejer,abel=abel)))
