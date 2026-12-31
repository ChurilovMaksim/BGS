import numpy as np,json
from scipy.integrate import quad
rng=np.random.default_rng(7633)
normal=0;periodic=0;vac=0;mix=0;tail=0; maxnorm=0; maxbroad=0
for _ in range(120):
 z=float(np.exp(rng.uniform(-2,3)))+1j*float(rng.uniform(-35,35))
 f=lambda x:2*z/(z*z+4*np.pi*np.pi*x*x)
 re=2*quad(lambda x:f(x).real,0,np.inf,epsabs=1e-10,limit=500)[0]
 im=2*quad(lambda x:f(x).imag,0,np.inf,epsabs=1e-10,limit=500)[0]
 err=abs(re+1j*im-1); assert err<2e-8;maxnorm=max(maxnorm,err);normal+=1
nodes,weights=np.polynomial.legendre.leggauss(40)
def broad_periodic(T,pts,a,b):
 roots=np.linspace(0,T,96,endpoint=False); y=roots[:,None]-np.array(pts)[None,:]
 z=b+a*nodes; r=np.exp(-z/T)
 K=(1-r[:,None,None]**2)/(1-2*r[:,None,None]*np.cos(2*np.pi*y[None,:,:]/T)+r[:,None,None]**2)/T
 F=np.exp(-a*np.tensordot(weights,K.sum(axis=2),axes=(0,0)))
 assert np.max(abs(F))<=1+1e-12
 return np.mean(F)
for M in range(9):
 for j in range(30):
  T=float(np.exp(rng.uniform(-1.3,2)))
  pts=rng.uniform(0,T,M)
  if M>=2:pts[1]=pts[0]
  a=float(np.exp(rng.uniform(-2,1)))
  L=12*T+2*a; t=float(rng.uniform(-25,25))
  b=L*(1-1j*t/2)+.4
  pred=np.exp(-2*a*M/T)
  val=broad_periodic(T,pts,a,b)
  err=abs(val-pred);assert err<2e-7
  maxbroad=max(maxbroad,err);periodic+=1;vac+=M==0
for _ in range(60):
 a=float(rng.uniform(.15,1.3));weights_mix=rng.dirichlet(np.ones(4))
 Ts=rng.uniform(.6,3,4); Ms=np.array([0,*rng.integers(1,7,3)])
 Lam=Ms/Ts; mean=weights_mix@Lam
 # scale component intensities to mean <= 1
 Ts=Ts*max(1,mean*1.1);Lam=Ms/Ts
 L=12*max(Ts)+2*a
 b=L*(1+1j*rng.uniform(-10,10))+.5
 vals=[broad_periodic(T,rng.uniform(0,T,M),a,b) for T,M in zip(Ts,Ms)]
 expected=weights_mix@np.exp(-2*a*Lam)
 assert abs(weights_mix@vals-expected)<2e-7
 # Unweighted seam benchmark after subtracting finite-Haar limit and undoing k.
 cue=(b*b*np.exp(-2*a)-a*a*np.exp(-2*b))/(b*b-a*a)
 k=4*a*a*b*b/(b*b-a*a)
 W=(weights_mix@vals-cue)/k
 D=(expected-np.exp(-2*a))/(4*a*a)
 assert abs(W-D-(np.exp(-2*b)-expected)/(4*b*b))<2e-7/max(a*a,1e-6)
 mix+=1
for N in [64,128,512,2048,8192]:
 for j in range(120):
  z=float(rng.uniform(.3,4))+1j*float(rng.uniform(-5,5))
  y=float(rng.uniform(-N/2,N/2))
  r=np.exp(-z/N)
  kN=(1-r*r)/(1-2*r*np.cos(2*np.pi*y/N)+r*r)/N
  assert abs(kN)*(1+y*y)<100*(1+abs(z))**3
  if abs(y)<5:
   k=2*z/(z*z+4*np.pi*np.pi*y*y)
   assert abs(kN-k)<100*(1+abs(z))/N**2
  tail+=1
print(json.dumps(dict(complex_kernel_normalization=normal,max_normalization_error=maxnorm,periodic_complex_broad=periodic,vacuum=vac,arbitrary_intensity_mixtures=mix,max_periodic_broad_error=maxbroad,finite_kernel_tail=tail,pass_all=True),indent=2))
