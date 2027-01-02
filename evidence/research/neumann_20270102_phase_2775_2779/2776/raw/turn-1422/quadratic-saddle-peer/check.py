import numpy as np, math, json, random
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
C=0
def check(b,m):
 global C
 if not b: raise RuntimeError(m)
 C+=1
rng=np.random.default_rng(54049)
for d in [1,2,3,5,11,29,60]:
 for j in range(10):
  # Actual structural type: repeated cyclic nearest-neighbor edges and strict diagonal margins.
  B=np.eye(d)*2.5
  for i in range(d):
   k=(i+1)%d
   if i!=k:
    B[i,k]-=.19; B[k,i]-=.19
  T=np.zeros((d,d,d))
  for i in range(d):
   k=(i+1)%d
   for ids,val in [((i,i,i),rng.uniform(-.05,.05)),((i,i,k),rng.uniform(-.05,.05)),((i,k,k),rng.uniform(-.05,.05))]:
    import itertools
    for p in set(itertools.permutations(ids)): T[p]+=val
  inv=np.linalg.inv(B)
  u=rng.normal(size=d)+1j*rng.normal(size=d);u=u/np.max(np.abs(u))*.01
  q=inv@np.einsum('ijk,j,k->i',T,u,u)/6
  Dq=inv@np.einsum('ijk,k->ij',T,u)/3
  check(abs(u@B@q-np.einsum('ijk,i,j,k',T,u,u,u)/6)<1e-12,'exact cubic cancellation')
  F=lambda z:-.5*z@B@z+np.einsum('ijk,i,j,k',T,z,z,z)/6
  check(abs(F(u+q)+.5*u@B@u)<.1*np.sum(np.abs(u)**4)+1e-15,'quartic residual')
  sign,logdet=np.linalg.slogdet(np.eye(d)+Dq)
  exact=logdet+1j*np.angle(sign)
  check(abs(exact-np.trace(Dq))<=2*np.linalg.norm(Dq,'fro')**2+1e-14,'log determinant bound')
  check(np.linalg.norm(inv,np.inf)<=1/min(B[i,i]-sum(abs(B[i,k]) for k in range(d) if k!=i) for i in range(d))+1e-12,'inverse max principle')
  Sigma=inv/(4*math.pi*71)
  diag=np.diag(Sigma);cor=Sigma/np.sqrt(diag[:,None]*diag[None,:]);p=np.linalg.eigvalsh(cor)[-1]+.05
  for k in range(5):
   # Exact correlated Gaussian product Hölder test, using quadratic one-site exponent.
   a=rng.uniform(0,.1,size=d)/diag/p
   mat=np.eye(d)-2*Sigma@np.diag(a);sg,ld=np.linalg.slogdet(mat)
   joint=-.5*ld; marginal=-.5*np.log(1-2*p*a*diag).sum()/p
   check(sg>0 and joint<=marginal+1e-12,'correlated Holder Gaussian determinant')
   l=rng.normal(size=d)+1j*rng.normal(size=d)
   v=l@Sigma@l
   check(abs(np.exp(v/2)-1)<=abs(v)/2*np.exp(abs(v)/2)+1e-12,'complex linear mgf')
# One-site quartic exponential bound under scaled Gaussian, including non-smooth cutoff.
for N in [11,41,131,1000,10000]:
 for sigma in [.02,.04,.06,.1]:
  for pM in [.3,1,2,4,8]:
   rho=.05
   # z=sqrt N*y standard dimensionless coordinate; integrate finite clipped contribution.
   lim=rho*math.sqrt(N)
   dens=lambda z:math.exp(-z*z/(2*sigma))/math.sqrt(2*math.pi*sigma)
   fun=lambda z:math.expm1(pM*(z*z+z**4)/N)*dens(z)
   extra=2*quad(fun,0,lim,epsabs=1e-12)[0]
   check(0<=extra<=50/N,'one-site quartic 1+C/N')
# Exact anti-example independent multiplication when correlation retained.
sig=np.array([[1,.9],[.9,1]])
joint=np.linalg.det(np.eye(2)-.2*sig)**-.5
marginal=(1-.2)**-1
check(joint>marginal,'independence false')
# Direct transformed contour integrals for a synthetic local analytic phase (not native FM001).
node,w=leggauss(70)
for d in [1,2,3]:
 B=np.eye(d)*2.7
 for i in range(d):
  j=(i+1)%d
  if i!=j:B[i,j]-=.12;B[j,i]-=.12
 inv=np.linalg.inv(B); coeff=np.linspace(.09,.16,d)
 # diagonal cubic tensor is a special local tensor, amplitude analytic and positive on real.
 for N in [71,251,801]:
  rho=min(.22,4/math.sqrt(N))
  grids=np.meshgrid(*([rho*node]*d),indexing='ij')
  W=np.meshgrid(*([rho*w]*d),indexing='ij');weights=np.prod(np.stack(W),axis=0).ravel()
  y=np.stack(grids,axis=-1).reshape(-1,d)
  u=(1-1j)*y
  q=(u*u*coeff)@inv.T/6
  z=u+q
  phase=-.5*np.einsum('ni,ij,nj->n',z,B,z)+np.sum(coeff*z**3,axis=1)/6
  jac=np.linalg.det(np.eye(d)[None,:,:]+inv[None,:,:]*(coeff[None,None,:]*u[:,None,:]/3))
  amp=np.exp(.1*np.sum(z,axis=1)+.03*np.sum(z*z,axis=1))
  Q=N**(d/2)*(1-1j)**d*np.dot(weights,jac*amp*np.exp(2j*np.pi*N*phase))
  principal=np.exp(-1j*np.pi*d/4)/math.sqrt(np.linalg.det(B))
  check(abs(Q/principal-1)<2*d/N+1e-7,'determinant-normalized relative integral')
print(json.dumps({'status':'PASS','checks':C},sort_keys=True))
