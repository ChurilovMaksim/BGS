if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite dimension-scaling controls for source 96a67c94."""
import json,sys,itertools
import numpy as np
rng=np.random.default_rng(202612312563)
def need(p,label):
 if not bool(p):raise RuntimeError(label)
if "--negative" in sys.argv:need(False,"intentional negative")
def adj(a):return a.conj().T
def tr(a):return np.trace(a)/len(a)
def unit(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
count={"actual_product_covariance":0,"rank_compression":0,"matrix_aperture":0,"mixed_cauchy":0,"left_convolution":0,"quantum_twist":0,"many_dimension_moment":0,"hessian_partial_rank":0,"even_index":0}
mx=0.
for n,d in ((3,2),(5,2),(3,3)):
 D=n**d; z=np.exp(2j*np.pi/n)
 X=np.roll(np.eye(n,dtype=complex),1,axis=0);Z=np.diag(z**np.arange(n))
 ds1=list(itertools.product(range(n),repeat=2))
 w1=np.array([np.exp(1j*np.pi*a*b/n)*np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b) for a,b in ds1])
 g=np.array([sum(np.exp(-np.pi*(j+n*k)**2/n) for k in range(-4,5)) for j in range(n)]);g=g/np.linalg.norm(g)
 q1=np.abs(np.einsum("i,kij,j->k",g.conj(),w1,g))**4
 phi1=np.array([sum(np.exp(-np.pi*((a+n*i)**2+(b+n*j)**2)/(2*n)) for i in range(-4,5) for j in range(-4,5)) for a,b in ds1])
 ids=list(itertools.product(range(n*n),repeat=d))
 def kron(mats):
  x=np.array([[1]],complex)
  for m in mats:x=np.kron(x,m)
  return x
 ws=np.array([kron([w1[i] for i in iset]) for iset in ids]);flat=ws.reshape(D*D,-1)/np.sqrt(D)
 q=np.array([np.prod(q1[list(ix)]) for ix in ids]);q[0]=0
 phi=np.array([np.prod(phi1[list(ix)]) for ix in ids])
 coords=[sum((ds1[i] for i in ix),()) for ix in ids];cmap={v:i for i,v in enumerate(coords)}
 # Symplectic Fourier signs immaterial for even Gaussian.
 chi=np.array([[z**sum(c[2*i]*e[2*i+1]-c[2*i+1]*e[2*i] for i in range(d)) for c in coords] for e in coords])
 b=(chi@q/D).real
 need(b.min()>=-1/D-2e-11,"true covariance scalar floor")
 # Exact true centered product Gaussian direction multiplier
 def T(p):return sum(c*(w@p@adj(w)) for c,w in zip(q,ws))/D
 for _ in range(10):
  r=int(rng.integers(1,D+1));V=unit(D);P=V[:,:r]@adj(V[:,:r]);coef=flat.conj()@P.ravel()/np.sqrt(D)
  direct=np.trace(P@T(P)).real
  finite=(D*np.sum(b*np.abs(coef)**2)).real
  need(abs(direct-finite)<1e-10,"exact rank compression")
  need(direct>= (b[0]+1/D)*r*r/D-r/D-1e-10,"DC corrected compression lower")
  count["rank_compression"]+=1
  K=unit(D);j=int(rng.integers(0,D*D))
  need(np.linalg.norm(T(ws[j])-b[j]*ws[j])<2e-10,"multiplier")
  count["actual_product_covariance"]+=1
  if _<3:
   def mat(A,B):return flat.conj()@(A@ws@adj(B)).reshape(D*D,-1).T/np.sqrt(D)
   def S(A,B):
    L=mat(A,B);return float(np.sum(phi[:,None]*phi[None,:]*abs(L)**2)/D)
   s0=S(V,np.eye(D));s1=S(V,V);s2=S(np.eye(D),np.eye(D))
   need(s0<=np.sqrt(s1*s2)+1e-10,"mixed sqrt")
   cc=(flat.conj()@V.ravel()/np.sqrt(D))
   # separable product exact Gaussian self-convolution on the finite Weyl group
   phiconv1=np.array([sum(phi1[j]*phi1[ds1.index(((a+k[0])%n,(b0+k[1])%n))] for j,(a,b0) in enumerate(ds1))/n for k in ds1])
   conv=np.array([np.prod(phiconv1[list(ix)]) for ix in ids])
   rhs=float(np.sum(conv*abs(cc)**2))
   mx=max(mx,abs(s0-rhs));need(abs(s0-rhs)<2e-10,"left convolution")
   count["matrix_aperture"]+=1;count["mixed_cauchy"]+=1;count["left_convolution"]+=1
# Exact nonlinear twist in d=2,3: independent direct Fourier convolution and mixed second difference
for n,d in ((5,2),(7,2),(9,2),(3,3),(5,3)):
 D=n**d;jj=list(itertools.product(range(n),repeat=d));shape=(n,)*d
 j=np.array(jj);x=j/n
 V=np.cos(2*np.pi*x[:,0])+.41*np.cos(2*np.pi*np.sum(x,axis=1))
 p1=np.array([sum(np.exp(-np.pi*(a+n*k)**2/(2*n)) for k in range(-4,5)) for a in range(n)])
 phi=np.prod(p1[j],axis=1);phif=np.fft.fftn(phi.reshape(shape)).ravel()/D
 ac=np.fft.ifftn(abs(np.fft.fftn(phi.reshape(shape)))**2).ravel().real
 index={tuple(v):i for i,v in enumerate(j)}
 for m in (-3,-1,0,1,2):
  result1=0.;result2=0j
  for i,a in enumerate(j):
   ap=np.array([index[tuple((v+a)%n)] for v in j])
   lam=np.exp(2j*np.pi*m*n*(V-V[ap]))
   ll=np.fft.fftn(lam.reshape(shape)).ravel()/D
   result1+=phi[i]**2*np.sum(ac*abs(ll)**2)/D
   corr=np.fft.ifftn(abs(np.fft.fftn(lam.reshape(shape)))**2).ravel()/D
   result2+=phi[i]**2*np.sum(abs(phif)**2*corr)
  need(abs(result1-result2)<2e-9,"true multidimensional twist Fourier identity")
  count["quantum_twist"]+=1
 for v in j:
  need((not np.any((2*v)%n))==(not np.any(v)),"odd torus antipodal")
  count["even_index"]+=1
for d in range(1,8):
 # explicit one-pair and two-pair Gaussian crossing factors
 m2=2.**(-d);m4=2.**(-2*d)*(2+(4./5)**d)
 need(m4>2*m2*m2 and m4<3*m2*m2,"crossing moment")
 for r in range(1,d+1):
  eig=np.zeros(d);eig[:r]=np.arange(1,r+1)
  small=np.prod(1+10000**2*eig**2/4)**(-.5)
  need(small<.001,"rank-deficient nonzero Hessian still decays")
  count["hessian_partial_rank"]+=1
 count["many_dimension_moment"]+=1
need(count["rank_compression"]==30 and count["quantum_twist"]==25,"coverage")
print(json.dumps({"result":"PASS","source_sha256":"96a67c94924f18064a88d1ccb2d985dd617851c988fafa7bf0d0df1634126bff","controls":count,"max_left_convolution_error":mx},indent=2,sort_keys=True))
