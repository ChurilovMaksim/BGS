import numpy as np, math,json
from numpy.polynomial.legendre import leggauss
from fractions import Fraction as Q
C=0
def check(b,m):
 global C
 if not b: raise RuntimeError(m)
 C+=1
# Native-structure synthetic mixed rough invariant density, full terminal macroscopic y range.
alpha=.99; eps=.055
def rho(u,s):return 1+eps*np.abs(u*s)**alpha
def phase(u,y,N,r):
 return (1-1/r)*u*y+eps*np.sign(u*y)*np.abs(u*y)**(alpha+1)*(1-r**(-alpha-1))/((alpha+1)**2*N**alpha)
node,w=leggauss(10)
def points(a,b,step):
 n=max(1,int(np.ceil((b-a)/step)));z=np.linspace(a,b,n+1);mid=(z[:-1]+z[1:])/2;span=(z[1:]-z[:-1])/2
 return (mid[:,None]+span[:,None]*node).ravel(),(span[:,None]*w).ravel()
maxscaled=0.
for N in [21,41,101,211]:
 for r in [5.4,35.1]:
  Vm=.35*N;Vp=.47*N
  u,uw=points(-.61,.71,.5/max(Vm,Vp))
  total=0j
  for a,b in [(-Vm,0),(0,Vp)]:
   y,yw=points(a,b,.35)
   for j in range(0,len(y),96):
    yy=y[j:j+96,None];uu=u[None,:]
    A=np.sqrt(rho(uu/r,yy/N)*rho(uu,yy/N))
    total+=np.dot(yw[j:j+96],(A*np.exp(2j*np.pi*phase(uu,yy,N,r)))@uw)
  err=abs(total-1/(1-1/r))*N**.98
  maxscaled=max(maxscaled,err)
  check(err<20,'macroscopic nonlinear terminal first moment')
  # Dyadic small mixed norm by separate increments, not isotropic interpolation.
  for k in [1,2,4,8,16]:
   l=k/N
   for a,b,c,d in [(.2,.3,.8,1.1),(-.1,.5,-1.7,-1.3),(.4,.6,1.1,1.9)]:
    dx=rho(b,l*d)-rho(a,l*d)-rho(b,l*c)+rho(a,l*c)
    check(abs(dx)<=eps*4*l**alpha*abs(b-a)**alpha*abs(d-c)**alpha,'rectangular small mixed norm')
# Exact finite all-threshold sweeps on actual forward difference starting at zero.
rng=np.random.default_rng(1284)
for T in range(2,20):
 P=(rng.integers(-20,21,size=T+1)+1j*rng.integers(-20,21,size=T+1)).tolist()
 D=[P[t]-(P[t+1] if t<T else 0) for t in range(T+1)]
 for d in range(1,T+2):
  Tj=2*T+1
  lhs=sum(sum(max(r+s-d-j+1,0)*D[r]*D[s].conjugate() for r in range(T+1) for s in range(T+1)) for j in range(Tj+1))
  rhs=abs(sum(P[1:]))**2-sum(P[r]*P[s].conjugate() for r in range(1,T+1) for s in range(1,T+1) if r+s<d)
  rhs+=2*(P[0].conjugate()*sum((s-d+1)*P[s] for s in range(d,T+1))).real
  check(abs(lhs-rhs)<1e-7,'exact unweighted sweep with correct boundary')
# Weighted exponent margins actual lambda and physical bound.
H=math.log(3+2*math.sqrt(2));eta=1e-5
check(-.98+.97*(1+eta/H)+1.94/(1000*H)<-.0088,'near two-time modulus margin')
check(-1.96+.4+.98*1.45<-.138,'discard low high-threshold sweep')
check(-.015+.4/(50*H)<-.0104,'full-slip absolute exterior margin')
print(json.dumps({'status':'PASS','checks':C,'max_scaled_direct_error':maxscaled},sort_keys=True))
