"""Independent finite controls for e9e5c7f0; no manuscript verifier import."""
import json, math
import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.special import logsumexp
if not __debug__: raise RuntimeError('assertions required')
rng=np.random.default_rng(8146251)
out={'source':'e9e5c7f0f852fefd0e76b42b01a53a6c1091a74106a935e2e6321a18a9d618fc'}
def basis(n):
 H=[]
 for i in range(n):
  b=np.zeros((n,n),complex); b[i,i]=1;H.append(b/(n**.5))
  for j in range(i):
   b=np.zeros((n,n),complex);b[i,j]=b[j,i]=1;H.append(b/(2*n)**.5)
   b=np.zeros((n,n),complex);b[i,j]=1j;b[j,i]=-1j;H.append(b/(2*n)**.5)
 return np.array(H)
def rt(A):
 u,v=np.linalg.eigh((A+A.T)/2)
 assert u.min()>-1e-10
 return (v*np.sqrt(np.maximum(u,0)))@v.T
ct=sing=psd=0;worst=0; ranks=set()
for n in (3,5,8,11):
 HH=basis(n)
 for rep in range(5):
  G=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));s,R=np.linalg.qr(G);s*=np.diag(R)/np.abs(np.diag(R))
  ang=[np.zeros(n),2*np.pi*np.arange(n)/n,np.linspace(0,4e-6,n),rng.uniform(0,2*np.pi,n),np.r_[np.zeros(n//2),rng.uniform(-1,1,n-n//2)]][rep]
  x=(s*np.exp(1j*ang))@s.conj().T
  for J in (2,4,8):
   pw=[np.linalg.matrix_power(x,j) for j in range(2*J+1)];p=np.trace(pw,axis1=1,axis2=2)
   for lag in (0.,.35,8.):
    j=np.arange(1,J+1);L=np.array([1j*np.sqrt(k)*np.exp(-k*lag/2)*np.einsum('hij,ji->h',HH,pw[k]) for k in j])
    C=np.concatenate((L.real,L.imag));A=C@C.T; D=np.diag(np.tile(j*np.exp(-j*lag)/2,2))
    H=np.array([[np.sqrt(k*l)/n*np.exp(-(k+l)*lag/2)*(p[k-l] if k>=l else p[l-k].conjugate()) for l in j] for k in j]);K=np.array([[-np.sqrt(k*l)/n*np.exp(-(k+l)*lag/2)*p[k+l] for l in j] for k in j])
    A2=np.block([[(H.real+K.real)/2,(K.imag-H.imag)/2],[(K.imag+H.imag)/2,(H.real-K.real)/2]])
    err=np.max(abs(A-A2));worst=max(worst,err);assert err<7e-12
    raw=np.array([abs(p[k])*np.exp(-k*lag/2) for k in range(1,2*J+1)])
    assert abs(A-D).max()<=J*raw.max()/n+9e-12
    lhs=np.linalg.norm(rt(A)-rt(D),'fro')**2;rhs=2*J*np.linalg.norm(A-D,2)
    assert lhs<=rhs+2e-10
    eig=np.linalg.eigvalsh(A);rank=np.count_nonzero(eig>1e-10);ranks.add(rank);sing+=int(rank<2*J)
    if lag<1.:
     # Construct the exact augmented predictable covariance and show original kernel is harmless.
     U,V=np.linalg.eigh(A);keep=U>1e-10
     Ai=(V[:,keep]/np.sqrt(U[keep]))@V[:,keep].T;P=V[:,keep]@V[:,keep].T
     assert np.linalg.norm(Ai@A@Ai+(np.eye(2*J)-P)-np.eye(2*J))<3e-6
     assert np.linalg.norm(rt(A)@Ai@C-C)<3e-5
     psd+=1
    ct+=1
out.update(true_lie_gram_full_matrices=ct,rank_deficient=sing,pseudoinverse_fills=psd,worst_gram_error=float(worst),observed_ranks=list(map(int,sorted(ranks))))
# Exact-degree 2d Gaussian cubature checks actual radial variance including proper complex variance, nonzero shifts.
nodes,w=hermgauss(5);w=w/math.sqrt(math.pi); X,Y=np.meshgrid(nodes,nodes); W=np.outer(w,w);num=0
for v in (.01,.38,1.):
 for s in (0.,.31,-.42+.3j,2.4j,5.):
  zz=(abs(s+math.sqrt(v)*(X+1j*Y))**2-v)*abs(s)**2
  m=np.sum(W*zz); var=np.sum(W*(zz-m)**2)
  assert abs(m-abs(s)**4)<3e-11
  assert abs(var-abs(s)**4*(v*v+2*v*abs(s)**2))<max(2e-11,1e-12*var)
  num+=1
out['exact_radial_gaussian_cubatures']=num
# Sharp input cap envelopes: use logs to stress rank N up to exp(256).
curves=0
for a in (1.15,1.7,3.):
 la=math.log(a);t=2*la
 for Lg in (8,16,32,64,128,256):
  for A in (.6,2.):
   j=np.arange(1,int(5*Lg/la)+1);lp=np.minimum(Lg,np.log(A)+.5*np.log(j)+j*la)
   # M_{1/a} without bounded-E4, only max damped amplitude bound
   base=logsumexp(2*lp-j*la-np.log(j));assert base<=Lg-.5*math.log(Lg)+math.log(40*(1+A*A)/min(1.,la))
   # enforce exactly unit fourth energy, check near endpoint and positive tilt.
   loss=max(0.,logsumexp(4*(lp-j*la-.5*np.log(j)))/4);p2=lp-loss
   K=math.ceil(4*Lg/t);E4=math.exp(logsumexp(4*(p2-j*la-.5*np.log(j))));assert E4<=1+1e-10
   L1=logsumexp(2*p2+j*(-2*la+2/Lg)-np.log(j))
   if -2*la+2/Lg<0: assert L1<= .5*math.log(K)+ 2*K/Lg+3
   delta=.04;L2=logsumexp(2*p2+j*(-2*la+2*delta*t)-np.log(j)); assert L2<4*delta*Lg+2*math.log(2+Lg)+8+abs(math.log(la))
   curves+=1
out['logarithmic_cap_splits']=curves
print(json.dumps(out,indent=2,sort_keys=True))
