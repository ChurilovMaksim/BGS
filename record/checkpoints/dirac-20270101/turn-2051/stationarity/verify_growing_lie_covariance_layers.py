if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import hashlib,pathlib,json,math,numpy as np
from collections import Counter
from fractions import Fraction
p=pathlib.Path(__file__).parent
source='bc4b321369751fa6b16afc9bcac209ae513540194cbda43d770d19c1d5c685f0'
assert hashlib.sha256((p/'native_growing_independent_lie_covariance_layers_common_tangent.md').read_bytes()).hexdigest()==source
rng=np.random.default_rng(20270101);C=Counter();E={}
def ht(a):return (a+a.conj().T)/2
def fn(a):return np.linalg.norm(a)**2
def nn(a):return fn(a)/len(a)
def rt(a):
 z,q=np.linalg.eigh(ht(a));assert z.min()>-1e-8
 return(q*np.sqrt(np.maximum(z,0)))@q.conj().T
def eq(a,b,k,tol=4e-8):
 e=abs(a-b);assert e<=tol,(k,e);E[k]=max(E.get(k,0),e);C[k]+=1
def unitary(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def lie(a,b):return 1j*(a@b-b@a)
def law(n,d):
 a=np.array([ht(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))) for i in range(d)])
 a-=np.trace(a,axis1=1,axis2=2)[:,None,None]*np.eye(n)/n
 a/=np.sqrt(sum(nn(x) for x in a));return a
def cov(a):
 v=a.reshape(len(a),-1).T/np.sqrt(len(a[0]));return v@v.conj().T
def omega(a,b):return cov(np.array([lie(x,y) for x in a for y in b]))
def variance(a):return sum(x@x for x in a)
for n in (2,3,5):
 for rep in range(12):
  a=law(n,3);b=law(n,3);u=unitary(n);U=np.kron(u,u.conj())
  # arbitrary shared-coordinate couplings, derive bracket covariance difference
  a1=u@a@u.conj().T;b1=u@b@u.conj().T
  w=np.array([lie(x,y) for x in a for y in b]);w1=np.array([lie(x,y) for x in a1 for y in b1]);X=cov(w);Y=cov(w1)
  eq(fn(Y-U@X@U.conj().T),0,'equivariant_bracket_covariance')
  delta=sum(nn(x-y) for x,y in zip(w,w1));assert fn(rt(X)-rt(Y))<=2*delta+1e-8;C['coupled_covariance_Hellinger']+=1
  da=sum(nn(x-y) for x,y in zip(a,a1));db=sum(nn(x-y) for x,y in zip(b,b1));
  assert delta<=8*(np.linalg.eigvalsh(variance(b)).max()*da+np.linalg.eigvalsh(variance(a1)).max()*db)+1e-8;C['independent_bracket_coupling_variance']+=1
  # Direct Hellinger coupling of common Gaussian coefficient basis through full real Hermitian coordinates.
  # Mixture transfer via rectangular concatenation, including nearly singular densities.
  a2=law(n,5);Z=cov(a2)
  lhs=fn(rt((X+Z)/2)-rt((Y+Z)/2));rhs=fn(rt(X)-rt(Y));assert lhs<=rhs+1e-8;C['rectangular_mixture_Hellinger']+=1
  # Positive bilinear covariance order from actual appended independent covariance factors.
  A=np.concatenate((np.sqrt(.25)*a,np.sqrt(.75)*a2));B=np.concatenate((np.sqrt(.35)*b,np.sqrt(.65)*a2))
  M=omega(A,B);M0=omega(a,b);assert np.linalg.eigvalsh(ht(M-.25*.35*M0)).min()>-1e-8;C['positive_bilinear_covariance_dominance']+=1
  # Raw normalized bracket covariance positive second moment, variance upper with independent leaves.
  wvar=variance(w);cap=4*np.linalg.eigvalsh(variance(a)).max()*np.linalg.eigvalsh(variance(b)).max()
  assert np.linalg.eigvalsh(wvar).max()<=cap+1e-8;C['matrix_bracket_variance_upper']+=1
# Exact rational recurrence bounds, layer domination across all growing prefix indices.
for K in (2,3,5,11,101):
 for e0,e in ((Fraction(1,9),Fraction(1,300)),(Fraction(1,100),Fraction(1,2000))):
  x=e0
  for j in range(1,35):
   x=K*(x+e);assert x<=K**j*(e0+2*e);C['exact_Ward_recurrence']+=1
for m in range(1,35):
 # mixture weights Y_{i+1}=(Y_i+R_i)/2; exact mass for all earlier laws
 w=[Fraction(1)]
 for i in range(m):w=[q/2 for q in w]+[Fraction(1,2)]
 assert sum(w)==1
 for i,j in [(i,j) for i in range(m+1) for j in range(m+1)]:
  assert w[i]>=Fraction(1,2**m) and w[i]*w[j]>=Fraction(1,2**(2*m));C['exact_all_layer_pair_domination']+=1
out={'status':'PASS','source':source,'counts':dict(C),'max_errors':E}
print(json.dumps(out,sort_keys=True));(p/'verify_growing_lie_covariance_layers.json').write_text(json.dumps(out,sort_keys=True)+'\n')
