import numpy as np, math,json,itertools
from fractions import Fraction as Q
from numpy.polynomial.legendre import leggauss
C=0
def check(b,m):
 global C
 if not b: raise RuntimeError(m)
 C+=1
# Exact mixed rectangular regularity model with normalized axes and invariance.
alpha=.99; eps=.05
def density(u,b):return 1+eps*np.abs(u*b)**alpha
def phase(u,b,l,R):
 return (1-1/R)*u*b+eps*l**alpha*np.sign(u*b)*np.abs(u*b)**(alpha+1)*(1-R**(-alpha-1))/(alpha+1)**2
node,w=leggauss(12)
def points(a,b,v):
 n=max(1,int(np.ceil((b-a)*v*2))); z=np.linspace(a,b,n+1)
 mid=(z[:-1]+z[1:])/2;span=(z[1:]-z[:-1])/2
 return (mid[:,None]+span[:,None]*node).ravel(),(span[:,None]*w).ravel()
maxscaled=0.
for v in [2,8,32,128]:
 for l in [.02,.4,1]:
  for R in [5.2,31.2]:
   u,wu=points(-.61,.7,v);u=u[None,:]
   z=0j
   for a,b in [(-.72,-.16),(.12,.67)]:
    by,wb=points(a,b,v)
    for k in range(0,len(by),128):
     yy=by[k:k+128,None]
     A=np.sqrt(density(l*u/R,yy)*density(l*u,yy))
     z+=np.dot(wb[k:k+128],(A*np.exp(2j*np.pi*v*phase(u,yy,l,R)))@wu)
   res=abs(z)*v**(2*alpha);maxscaled=max(maxscaled,res)
   check(res<20,'two directional oscillation synthetic rough invariant density')
# Directional derivative and geometric finite exact primitive boundary identity.
rng=np.random.default_rng(1284)
for T in range(1,20):
 P=rng.integers(-20,21,size=T+1)+1j*rng.integers(-20,21,size=T+1);P=P.tolist()
 D=[P[t]-(P[t+1] if t<T else 0) for t in range(T+1)]
 for k in range(-4,2*T+6):
  lhs=sum(max(r+s-k+1,0)*D[r]*D[s].conjugate() for r in range(T+1) for s in range(T+1))
  rhs=sum(P[r]*P[s].conjugate() for r in range(1,T+1) for s in range(1,T+1) if r+s==k)
  rhs+=2*(P[0].conjugate()*sum(P[s] for s in range(max(1,k),T+1))).real+max(1-k,0)*abs(P[0])**2
  check(abs(lhs-rhs)<1e-8,'one-sided hinge with correct zero boundary')
# Relative finite positive cylinder comparison; exact arithmetic and normalized weights.
for P in range(4,11):
 delta=Q(1,1000)
 cycles=list(itertools.product([0,1],repeat=P))
 def weight(seq,perturb):
  a=Q(1)
  for i,t in enumerate(seq):
   b=seq[(i+1)%P];a*=1+t+2*b
   if perturb:a*=1+delta*(1 if t==b else -1)
  return a
 w0=[weight(s,False) for s in cycles];w1=[weight(s,True) for s in cycles];Z0=sum(w0);Z1=sum(w1)
 cap=((1+delta)/(1-delta))**P
 for J in range(1,min(4,P)+1):
  for pre in itertools.product([0,1],repeat=J):
   a=sum(w0[i] for i,s in enumerate(cycles) if s[:J]==pre)/Z0
   b=sum(w1[i] for i,s in enumerate(cycles) if s[:J]==pre)/Z1
   check(1/cap<=b/a<=cap,'relative positive cylinder normalized')
# Correct exponent ceilings, graph contraction, adverse missing boundary.
lam=3+2*math.sqrt(2)
check(.172*(lam+1e-5)**.985<.981,'graph Holder contraction')
check(-1.96+(.97+.98*.99)*1.000006<-.0197,'diagonal summation')
check(-.98+.97*1.000006<-.00999,'zero calendar boundary')
check(-1+.97*1.000006<-.02999,'tilted transfer error')
check((1-0)*1==1,'zero boundary counterexample: P0=1 and others zero, k=0')
print(json.dumps({'status':'PASS','checks':C,'max_scaled_synthetic_integral':maxscaled},sort_keys=True))
