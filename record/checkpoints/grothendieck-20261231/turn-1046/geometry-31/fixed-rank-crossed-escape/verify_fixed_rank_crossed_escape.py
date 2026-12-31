import numpy as np,json
rng=np.random.default_rng(312026)
L=np.array([[2,1],[1,1]],int)
def polar(a):
 u,s,v=np.linalg.svd(a); return u@v
def dist(x,y):return np.max(np.abs(x-y))
def norm(a):return np.linalg.norm(a,2)
checks=0; neg=0; maxerr=0
for mod in [2,3,4,5,7,9,11,13]:
 for _ in range(10):
  seed=rng.integers(mod,size=2); cur=seed.copy(); orbit=[]
  while not orbit or not np.array_equal(cur,seed):
   orbit.append(cur.copy());cur=(L.T@cur)%mod
  if len(orbit)>20:continue
  k=len(orbit);mult=int(rng.integers(1,4));r=k*mult
  t=rng.random(2); alpha=t-L.T@t
  xs=np.exp(2j*np.pi*(np.repeat(np.array(orbit),mult,axis=0)/mod+t))
  V=np.zeros((r,r),complex)
  for a in range(k):
   b=(a+1)%k;V[a*mult:(a+1)*mult,b*mult:(b+1)*mult]=polar(rng.normal(size=(mult,mult))+1j*rng.normal(size=(mult,mult)))
  D=[np.diag(xs[:,q]) for q in range(2)]
  for e in [1e-8,1e-11,1e-14]:
   Vn=polar(V+e*(rng.normal(size=(r,r))+1j*rng.normal(size=(r,r))))
   xn=xs*np.exp(1j*e*rng.normal(size=xs.shape));Dn=[np.diag(xn[:,q]) for q in range(2)]
   F=np.exp(2j*np.pi*alpha)[None,:]*np.prod(xn[:,:,None]**L[None,:,:],axis=1)
   eta=max(norm(Vn@Dn[i]@Vn.conj().T-np.diag(F[:,i])) for i in range(2))
   assert np.max(np.abs(Vn[:,:,None]*(xn[None,:,:]-F[:,None,:])))<=eta+1e-14
   if k>1:
    assert np.max(np.abs(Vn[:,:,None]*(xn[None,:,:]-xn[:,None,:])))>.01; neg+=1
   # Actual clusters by a scale between in-orbit and inter-orbit distances.
   s=max(1e-6,np.sqrt(eta)); groups=[np.arange(a*mult,(a+1)*mult) for a in range(k)]
   assert all(max(dist(xn[a],xn[b]) for a in g for b in g)<s for g in groups)
   if k>1: assert min(dist(xn[a],xn[b]) for i,g in enumerate(groups) for j,h in enumerate(groups) if i!=j for a in g for b in h)>s
   B=Vn.copy();V0=np.zeros_like(Vn)
   for a,g in enumerate(groups):
    h=groups[(a+1)%k]; V0[np.ix_(g,h)]=polar(Vn[np.ix_(g,h)])
   y=np.zeros(r,complex); y[:mult]=rng.normal(size=mult)+1j*rng.normal(size=mult);y/=np.linalg.norm(y)
   for j in [-31,-13,-1,0,1,13,31]:
    U=np.linalg.matrix_power(Vn,j)
    for i in range(2):
     z=U@Dn[i]@U.conj().T@y
     actual=np.sqrt(max(0,2-2*abs(np.vdot(y,z))))
     bound=mult*s+2*abs(j)*norm(Vn-V0)
     # direct min phase avoids precision floor of sqrt subtraction
     actual=np.linalg.norm(z-y*np.vdot(y,z)/abs(np.vdot(y,z)))
     assert actual<=bound+1e-12;maxerr=max(maxerr,actual);checks+=1
print(json.dumps(dict(signed_power_checks=checks,wrong_affine_controls=neg,max_direct_defect=maxerr)))
