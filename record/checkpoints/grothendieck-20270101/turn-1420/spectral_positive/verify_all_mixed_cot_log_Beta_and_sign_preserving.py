import numpy as np, itertools, math,json
from scipy.integrate import quad
from scipy.special import comb
rng=np.random.default_rng(907101)

def cyc(p):
 seen=set();cs=[]
 for i in range(len(p)):
  if i not in seen:
   a=[];j=i
   while j not in seen:seen.add(j);a.append(j);j=p[j]
   cs.append(a)
 return cs

def comps(n,k):
 if k==1:
  if n>=1:yield (n,)
 elif n>=k:
  for i in range(1,n-k+2):
   for rest in comps(n-i,k-1):yield (i,)+rest

def mul(A,B,m):
 C=np.zeros((m+1,m+1),complex)
 for i in range(m+1):
  for j in range(m+1):
   C[i:,j:]+=A[i,j]*B[:m+1-i,:m+1-j]
 return C

def h_series(a,m):
 # complete homogeneous X_i in bivariate z,zeta; n coefficient up to 2m
 H=np.zeros((2*m+1,m+1,m+1),complex);H[0,0,0]=1
 for aa in a:
  X=np.zeros((m+1,m+1),complex)
  for d in range(1,m+1):X[d,0]=aa**d;X[0,d]=aa.conjugate()**d
  G=np.zeros_like(H);G[0,0,0]=1
  for n in range(1,2*m+1):G[n]=mul(G[n-1],X,m)
  HH=np.zeros_like(H)
  for n in range(2*m+1):
   for k in range(n+1):HH[n]+=mul(H[k],G[n-k],m)
  H=HH
 return H

checks=[]
for N,m in ((3,2),(4,2),(5,3)):
 a=np.exp(1j*rng.uniform(0,2*np.pi,N));r=lambda n:np.sum(a**n)
 H=h_series(a,m)
 beta=4*np.pi*m*m*sum((-1)**n*math.factorial(n-2)/math.prod(range(N,N+n))*H[n,m,m] for n in range(2,2*m+1))
 direct=0j
 for j in range(1,m+1):
  for l in range(1,m+1):
   common=4*np.pi*m*m*(-1)**(j+l)*math.factorial(j+l-2)/(math.factorial(j)*math.factorial(l)*math.prod(range(N,N+j+l)))
   coeff=0j
   for ds in comps(m,j):
    for dt in comps(m,l):
     d=list(ds)+[-a for a in dt]
     for p in itertools.permutations(range(j+l)):
      coeff+=np.prod([r(sum(d[i] for i in c)) for c in cyc(p)])
   direct+=common*coeff
 assert abs(direct-beta)<1e-8*(1+abs(beta)),(N,m,direct,beta)
 assert beta.real>=-1e-9 and abs(beta.imag)<1e-8
 checks.append(dict(N=N,m=m,permutation=float(direct.real),beta=float(beta.real),error=float(abs(direct-beta))))
# Cot log kernel complex right half-plane, independent h and t integrals.
logchecks=[]
for a,b in [(1.2+.4j,.7-.2j),(.15+2j,3-.9j),(1.,.5+.2j),(.2+6j,.3-4j)]:
 def L(h):return (np.log(h-1j*a)-np.log(h-1j))*(np.log(h+1j*b)-np.log(h+1j))
 integ=quad(lambda h:L(h).real,-np.inf,np.inf,epsabs=1e-9)[0]+1j*quad(lambda h:L(h).imag,-np.inf,np.inf,epsabs=1e-9)[0]
 f=lambda w:w*np.log(w)
 formula=2*np.pi*(f(a+b)-f(a+1)-f(b+1)+f(2.))
 assert abs(integ-formula)<1e-7*(1+abs(formula)),(a,b,integ,formula)
 logchecks.append(float(abs(integ-formula)))
# Exact all-order beta cot sum on selected scalar hook polynomials for arbitrary durations.
from math import comb
cot=[]
for N in (5,11,37):
 for d in ([2,3,7],[1,1,1,9]):
  m=sum(d)
  # M0, Mlast coefficients at T=1+x, all finite degrees
  for kind in ('zero','last'):
   if kind=='zero': coeff=np.array([-sum(comb(di,j) if di>=j else 0 for di in d)/len(d) for j in range(1,m+1)])
   else: coeff=np.array([sum(comb(m-di,j) if m-di>=j else 0 for di in d)/len(d)-(comb(m,j) if m>=j else 0) for j in range(1,m+1)])
   val=0.
   for j in range(1,m+1):
    for l in range(1,m+1):
     val+=4*np.pi*(-1)**(j+l)*math.factorial(j+l-2)/math.prod(range(N,N+j+l))*coeff[j-1]*coeff[l-1]
   def M(u):
    T=1-u
    return 1-np.mean([T**di for di in d]) if kind=='zero' else np.mean([T**(m-di) for di in d])-T**m
   integ=4*np.pi/N*quad(lambda u:(1-u)**N*(M(u)/u)**2,0,1,epsabs=1e-11)[0]
   assert abs(val-integ)<1e-8*(1+abs(integ)),(N,d,kind,val,integ)
   cot.append(dict(N=N,d=d,kind=kind,finite=val,beta=integ,error=abs(val-integ)))
# Endpoint integrals as k increases with equal and mild varying durations; normalized ratios.
end=[]
for N in (200,1000):
 for k in (10,30,70):
  d=np.full(k,N//k,dtype=int);d[:N-d.sum()]+=1;m=d.sum();dbar=m/k
  def M0(u):return -np.mean(np.expm1(d*np.log1p(-u)))
  def Mlast(u):return np.exp(m*np.log1p(-u))*np.mean(np.expm1(-d*np.log1p(-u)))
  I0=quad(lambda u:(1-u)**N*(M0(u)/u)**2,0,.8,epsabs=1e-10)[0]
  Il=quad(lambda u:(1-u)**N*(Mlast(u)/u)**2,0,.8,epsabs=1e-10)[0]
  r0=I0/(dbar*dbar/(N+1));rl=Il/(dbar*dbar/(N+2*m+1))
  assert abs(r0-1)<.25 and abs(rl-1)<.25
  end.append(dict(N=N,k=k,r0=r0,rl=rl))
# Radial entropy identity for a fixed arbitrary realization of weights, directly from beta/Laplace.
entropy=[]
for N in (5,23):
 a=np.exp(1j*rng.uniform(0,2*np.pi,N));w=rng.dirichlet(np.ones(N));r=np.exp(-1/N);theta=np.arange(4096)*2*np.pi/4096
 R=np.real(((1+r*np.exp(1j*theta[:,None])*a)/(1-r*np.exp(1j*theta[:,None])*a))@w)
 target=4*np.pi*np.mean(R*np.log(R))
 # stable small-t difference use expm1, mean R is 1 quadrature exact to high precision.
 value=2*np.pi*quad(lambda t:np.mean(np.expm1(-2*t*R)-np.expm1(-2*t))/t**2,0,np.inf,epsabs=1e-7)[0]
 assert abs(value-target)<1e-6
 entropy.append(dict(N=N,entropy=float(target),laplace=float(value)))
with open('verify_all_mixed_cot_log_Beta_and_sign_preserving.json','w') as f:json.dump({'status':'PASS','all_mixed_coefficients':checks,'complex_log_kernel':logchecks,'all_order_cot_hook':cot,'endpoint_integrals':end,'radial_entropy':entropy},f,indent=2)
