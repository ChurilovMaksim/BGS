if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction
import hashlib,pathlib,json,math
import numpy as np
from scipy.integrate import quad
p=pathlib.Path(__file__).parent
f=(p/'../early_kac/packet/full_native_one_height_shifted_reciprocal_operator_weak_law_tomography.md')
source=hashlib.sha256(f.read_bytes()).hexdigest()
C=Counter();E={};rng=np.random.default_rng(20270101)
def eq(a,b,k,tol=1e-8):
 e=abs(a-b);assert e<=tol,(k,e);E[k]=max(E.get(k,0),e);C[k]+=1
def pk(H,t):return H/(np.pi*(H*H+t*t))
def periodic(H,N,t):
 v=2*np.pi*H/N;phi=2*np.pi*t/N
 return np.sinh(v)/(N*(np.cosh(v)-np.cos(phi)))
# Exact pair resolvent diagonal reciprocal vs positive Poisson periodization.
for N in (5,11,41,97):
 for a in (.01,.2,1.3):
  S=np.sqrt(1+(a*N)**2);r=(S-1)/(S+1);H=-N*np.log(r)/(2*np.pi)
  for rep in range(10):
   x=rng.uniform(-N/2,N/2,N)
   if rep%3==0:x[-2:]=x[0]
   u=rng.uniform(-2,2);d=x[:,None]-x[None,:]+u
   raw=1/(1+a*np.sum(1/(1+(a*N)**2/2*(1-np.cos(2*np.pi*d/N))),axis=1))
   rec=1/(1+(a*N/S)*np.sum(periodic(H,N,d),axis=1))
   eq(float(np.max(abs(raw-rec))),0,'exact_original_pair_reciprocal')
# Anchor cap and all tail factor differences, including huge multiplicity without count UI.
for H in (.1,.7,2):
 for u0 in (0,-1.7,2.4):
  c=min(pk(H,u0-1),pk(H,u0+1))
  for m in (1,5,100,10**5):
   for tail in (.001,.4,5):
    v=c*m+rng.uniform(0,1);a=m/(1+v);b=m/(1+v+tail)
    assert a<=1/c+1e-9 and 0<=a-b<=tail/(4*c)+1e-9;C['anchor_cap_and_tail']+=1
    p1=np.array([.1,.35,.8]);p2=np.array([.2,.3,.7]);k=[1,3,7]
    T=math.prod(x**j for x,j in zip(p1,k));Tp=math.prod(x**j for x,j in zip(p2,k))
    assert abs(T-Tp)<=sum(j*abs(x-y) for x,y,j in zip(p1,p2,k));C['reciprocal_product_telescope']+=1
# Positive semigroup and regularized Cauchy imaginary part with independent numerical real integrals.
for rep in range(40):
 H=float(rng.uniform(.25,2));h=float(rng.uniform(.3,2));x=float(rng.uniform(-4,4));y=float(rng.uniform(-4,4))
 res=quad(lambda z:pk(H,x-z)*pk(h,z-y),-np.inf,np.inf,epsabs=1e-11)[0]
 eq(res,pk(H+h,x-y),'Poisson_semigroup_independent_quad')
 pts=rng.uniform(-7,7,10);weights=rng.integers(-3,4,10)
 G=sum(w*(1/(q-complex(x,H))-q/(1+q*q)) for w,q in zip(weights,pts))
 eq(G.imag,np.pi*sum(w*pk(H,x-q) for w,q in zip(weights,pts)),'signed_regularized_Cauchy_imag')
# Exact periodic-count Palm inversion via finite uniform origin quadrature over piecewise-constant indicator.
# Mixture with vacuum plus periodic points of repeated labels. Compare non-vac mass restricted to window.
for P,labels in ((3,[.2,.2,1.1]),(5,[.3,1.2,1.2,4.7]),(7,[.1,3.8,5.9])):
 for R in (.23,.8,2.2,4.8):
  # both sides are integrals of piecewise constant reciprocal counts; integrate each Palm shift over [-R,R).
  breaks=sorted({0.0,float(P)}|{(x+s)%P for x in labels for s in (-R,R)})
  def cnt(t):
   return sum(-R<=x-t+l*P<R for x in labels for l in range(-5,6))
  left=sum((b-a) for a,b in zip(breaks[:-1],breaks[1:]) if cnt((a+b)/2)>0)/P
  right=0
  for x in labels:
   rooted=[y-x+l*P for y in labels for l in range(-6,7)]
   bb=sorted({-R,R}|{s-z for z in rooted for s in(-R,R) if -R<s-z<R})
   for a,b in zip(bb[:-1],bb[1:]):
    t=(a+b)/2;m=sum(-R-t<=z<R-t for z in rooted);assert m>0
    right+=(b-a)/(P*m)
  for w in (.1,.4,1):eq(w*left,w*right,'exact_piecewise_Palm_window_mass')
out={'status':'PASS','source':source,'counts':dict(C),'max_errors':E}
print(json.dumps(out,sort_keys=True));(p/'audit_one_height_campbell_tomography.json').write_text(json.dumps(out,sort_keys=True)+'\n')
