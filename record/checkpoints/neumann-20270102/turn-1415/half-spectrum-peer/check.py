import numpy as np, math, json, random
from numpy.polynomial.legendre import leggauss
from scipy.special import sici
C=0
def check(b,m):
 global C
 if not b: raise RuntimeError(m)
 C+=1
alpha=.99; eps=.07
def phase(u,y,N,r):
 return (1-1/r)*u*y+eps*np.sign(u*y)*np.abs(u*y)**(alpha+1)*(1-r**(-alpha-1))/((alpha+1)**2*N**alpha)
def a(u,s):return 1+eps*np.abs(u*s)**alpha
def integ(N,r,am,ap,Vminus,Vplus,sgn):
 # Independent direct tensor Gauss quadrature in native coordinates, split at 0.
 n,w=leggauss(12)
 def interval(a,b,step):
  k=max(1,int(np.ceil((b-a)/step))); z=np.linspace(a,b,k+1)
  mid=(z[:-1]+z[1:])/2;span=(z[1:]-z[:-1])/2
  return (mid[:,None]+span[:,None]*n).ravel(),(span[:,None]*w).ravel()
 V=max(Vminus,Vplus)
 ux,uw=zip(*(interval(x,y,.5/max(V,1)) for x,y in [(-am,0),(0,ap)]));ux=np.concatenate(ux);uw=np.concatenate(uw)
 yx,yw=zip(*(interval(x,y,.3) for x,y in [(-Vminus,0),(0,Vplus)]));yx=np.concatenate(yx);yw=np.concatenate(yw)
 out=0j
 for j in range(0,len(yx),128):
  y=yx[j:j+128,None];u=ux[None,:]
  M=np.sqrt(a(u/r,y/N)*a(u,y/N))
  val=M*np.exp(2j*np.pi*sgn*phase(u,y,N,r))
  out+=np.dot(yw[j:j+128],val@uw)
 return out
rng=random.Random(711058)
max_ratio=0.
for n in [1,2,3]:
 N=41.**n
 for k in range(4):
  r=5.1**(k+1);am=rng.uniform(.51,.81);ap=rng.uniform(.51,.81)
  Vm=N**.497*rng.uniform(.7,1.1);Vp=N**.497*rng.uniform(.7,1.1)
  Z=integ(N,r,am,ap,Vm,Vp,(-1)**k); target=1/(1-1/r)
  ratio=abs(Z-target)*N**.492
  max_ratio=max(max_ratio,ratio)
  check(ratio<10,'rough native-coordinate convergence')
  for star in [-am,ap]:
   c=1-1/r
   for y in np.linspace(-Vm,Vp,103):
    if abs(y)<1: continue
    z=phase(star,y,N,r)/(c*star)
    prime=(c*star+eps*np.sign(star)*abs(star)**(alpha+1)*(1-r**(-alpha-1))*abs(y)**alpha/((alpha+1)*N**alpha))/(c*star)
    check(prime>0,'monotone second face')
    check(abs(z/y-1)<=eps*(abs(y)/N)**alpha,'face ratio cap')
    check(abs(prime-1)<=2*eps*(abs(y)/N)**alpha,'face derivative cap')
    # The Jacobian of dy/y divided by dz/z is z/(y z').
    check(abs(z/(y*prime)-1)<=3*eps*(abs(y)/N)**alpha,'log Jacobian cap')
# Exact exponent budgets in rational arithmetic.
from fractions import Fraction as Q
check(Q(99,100)-Q(49701,100000)>Q(4920,10000),'remainder exponent')
check(Q(99,100)*(1-Q(49701,100000))>Q(4920,10000),'face Jacobian exponent')
check(Q(4920,10000)-Q(490004,1000000)-Q(557,1000000)>0,'weighted root square margin')
check((.4*math.sqrt(3+2*math.sqrt(2))*math.exp(1e-5/2+1/500))<1,'summable quantum trace remainder')
# Wrong omission of second face sign: not a real Dirichlet limit.
check(abs(1/(1-1/5.8)-0)>1,'single face cannot replace paired origin')
print(json.dumps({'status':'PASS','checks':C,'max_scaled_direct_error':max_ratio},sort_keys=True))
