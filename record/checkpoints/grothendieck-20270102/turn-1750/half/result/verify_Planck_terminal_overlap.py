import numpy as np,json
rng=np.random.default_rng(81490)
J=np.array([[0,1],[-1,0.]])
def Q(s,l):
 P=np.outer(s,l); return (P@J+(P@J).T)/2
err=0
for _ in range(500):
 s=rng.normal(size=2);s/=np.linalg.norm(s)
 l=s+.3*rng.normal()*np.array([-s[1],s[0]])
 err=max(err,abs(np.linalg.det(Q(s,l))+.25))
assert err<1e-14
fouriererr=[];parityerr=[];near=[]
for N in [41,127,257,1001]:
 K=int(np.ceil(5*np.sqrt(N)))
 a=np.arange(-K,K+1); kk=np.stack(np.meshgrid(a,a,indexing='ij'),axis=-1).reshape(-1,2)
 ell=np.stack(np.meshgrid(np.arange(-2,3),np.arange(-2,3),indexing='ij'),axis=-1).reshape(-1,2)
 s=np.array([.3,.954]);s/=np.linalg.norm(s); l=s+.4*np.array([-s[1],s[0]])
 Q1=Q(s,l)
 for u in [np.array([.7,.3]),np.array([2.,-.8]),np.array([.1,-.4])]:
  d=u/np.sqrt(N)
  ang=.7*d[0]-.2*d[1]
  R=np.array([[np.cos(ang),-np.sin(ang)],[np.sin(ang),np.cos(ang)]])
  Q2=Q(R@s,R@l)
  B=np.eye(2)+1j*(Q1-Q2)
  f=np.sum(np.exp(-np.pi*np.einsum('ki,ij,kj->k',kk,B,kk)/N+2j*np.pi*(kk@d)))/N**2
  de=d-ell
  g=np.sum(np.exp(-np.pi*N*np.einsum('ki,ij,kj->k',de,np.linalg.inv(B),de)))/(N*np.sqrt(np.linalg.det(B)))
  e=abs(f-g)*N
  fouriererr.append(e)
  assert e<1e-9
  # first-order imaginary phase correction on local scale
  Del=Q1-Q2
  approx=np.pi*u@Del@u-.5*np.trace(Del)
  near.append(dict(n=N,scaled_distance=float(np.linalg.norm(u)),phase=float(np.angle(g)),residual=float(abs(np.angle(g)-approx))))
  parityerr.append(abs(np.sum((kk[:,0]/np.sqrt(N)+2*(kk[:,1]/np.sqrt(N))**3)*np.exp(-np.pi*np.sum(kk**2,axis=1)/N)))/N)
# exact periodized coherent seed midpoint character
seederr=[]
for N in [41,127,257]:
 j=np.arange(N); psi=sum(np.exp(-np.pi*(j+z*N)**2/N) for z in range(-2,3))
 psi/=np.linalg.norm(psi)
 for _ in range(20):
  a,b=rng.integers(-int(np.sqrt(N)),int(np.sqrt(N))+1,size=2)
  G=np.sum(psi*psi[(j+a)%N]*np.exp(2j*np.pi*b*(j+a/2)/N))
  ref=np.exp(-np.pi*(a*a+b*b)/(2*N))
  seederr.append(abs(G-ref))
assert max(seederr)<1e-10
# Cubic ribbon check for smooth nonlinear symplectic kick composed with L.
# Integration via Gauss-Legendre; independent of literal tiny coupling.
from numpy.polynomial.legendre import leggauss
v=np.array([.6,.8]);L=np.array([[3.,-4.],[-2.,3.]])
x=np.array([.23,.41]);eps=.04
def F(x):
 a=L@x
 return a+np.array([eps*np.sin(2*np.pi*a[1]),0.])
def DF(x):
 a=L@x
 return np.array([[1.,eps*2*np.pi*np.cos(2*np.pi*a[1])],[0.,1.]])@L
z,w=leggauss(20); z=(z+1)/2;w/=2
cub=[]
for h in [1e-2,1e-3,1e-4,1e-5]:
 q=h*v
 area=.5*sum(wi*(F(x+ti*q)-F(x))@J@(DF(x+ti*q)@q) for ti,wi in zip(z,w))
 cub.append(dict(h=h,area=float(area),area_over_h3=float(area/h**3)))
assert max(abs(c['area_over_h3']) for c in cub)<100
assert max(parityerr)<1e-12
print(json.dumps(dict(dyad_det_checks=500,max_det_error=err,overlap_checks=len(fouriererr),max_scaled_overlap_error=max(fouriererr),max_odd_parity_error=max(parityerr),near=near,coherent_checks=len(seederr),max_coherent_error=max(seederr),ribbon_cubic=cub),indent=2))
