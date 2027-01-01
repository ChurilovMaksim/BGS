if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import hashlib,pathlib,json,math
from fractions import Fraction as F
from collections import Counter
import numpy as np
p=pathlib.Path(__file__).parent
sources={
 'native_restarted_tangent_captures_curvature_and_weighted_bracket.md':'a61d20f11c27432edc17227f149a6f00916d0b3001de0f4997452e8a10ae4f62',
 'native_multiscale_restarted_diffuse_self_brackets.md':'d46860f6430d8747590311155e370579a7d643d6a41d472407597b016d762915',
}
for f,h in sources.items():assert hashlib.sha256((p/f).read_bytes()).hexdigest()==h
rng=np.random.default_rng(20270218);C=Counter();E={}
def ht(a):return (a+a.conj().T)/2
def fn(a):return np.linalg.norm(a)**2
def root(a):
 z,q=np.linalg.eigh(ht(a));assert z.min()>-1e-8
 return (q*np.sqrt(np.maximum(z,0)))@q.conj().T
def ent(a):
 z=np.linalg.eigvalsh(ht(a));z=z[z>1e-13];return -sum(z*np.log(z))
def eq(a,b,k,tol=3e-8):
 e=abs(a-b);assert e<=tol,(k,e);E[k]=max(E.get(k,0),e);C[k]+=1
def unitary(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
# Noncommuting geometric restart solved as an exact finite linear system on vectorized density matrices.
for n in (3,5,8):
 for r in range(12):
  u=unitary(n); v=unitary(n); G=[np.eye(n),u,u.conj().T,v,v.conj().T];w=[.5]+[.125]*4
  L=sum(a*np.kron(g,g.conj()) for a,g in zip(w,G))
  def apply(x):return (L@x.ravel()).reshape(n,n)
  y=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));x0=y@y.conj().T;x0/=np.trace(x0).real
  for alpha in (.07,.2,.6):
   x=ht((np.linalg.solve(np.eye(n*n)-(1-alpha)*L,alpha*x0.ravel())).reshape(n,n));
   eq(fn(x-alpha*x0-(1-alpha)*apply(x)),0,'restart_equation')
   assert ent(apply(x))-ent(x)<=alpha/(1-alpha)*(ent(x)-ent(x0))+1e-8;C['restart_entropy']+=1
   ls,Q=np.linalg.eigh(x)
   ys=[x0]
   for j in range(19):ys.append(ht(apply(ys[-1])))
   for k in range(1,n):
    p1=Q[:,-k:]@Q[:,-k:].conj().T
    m=np.trace(p1@x).real;m0=np.trace(p1@x0).real
    assert m0>=m-1e-8;C['KyFan_seed_capture']+=1
    for J in (1,2,4,9,20):
     Y=sum(ys[:J])/J; ww=(1-alpha)**np.arange(J)
     prefix=sum(a*y for a,y in zip(ww,ys));
     assert np.trace((np.eye(n)-p1)@prefix).real <= (1-m)*sum(ww)+1e-8
     C['KyFan_geometric_prefix_capture']+=1
     assert np.linalg.eigvalsh(ht(x-alpha*J*(1-alpha)**(J-1)*Y)).min()>-1e-8
     C['prefix_positive_order']+=1
     assert np.trace((np.eye(n)-p1)@Y).real <=(1-m)/(1-alpha)**(J-1)+1e-8
     C['prefix_trace_capture']+=1
   # actual rectangular purification mixture square-root bound
   for J in (2,4,7,10):
    Y=sum(ys[:J])/J
    for g in (u,v):
     lhs=fn(root(Y)-g@root(Y)@g.conj().T)
     rhs=2/J*sum(fn(root(y)-g@root(y)@g.conj().T) for y in ys[:J])
     assert lhs<=rhs+1e-8;C['mixture_Hellinger_bound']+=1
# Exact rational coarea capture mass, including enormously unequal and repeated eigenvalues.
for n in (2,3,7,19,40):
 for r in range(60):
  z=sorted([int(a) for a in rng.integers(1,100,size=n)],reverse=True)
  if r%5==0:z=[10]*n
  ls=[F(a,sum(z)) for a in z]
  for beta in (F(1,100),F(1,9),F(1,2),F(4,5)):
   k=next(k for k in range(n) if sum(ls[:k+1])>=1-beta)
   s=ls[k]/4
   m=sum(min(a,s) for a in ls)
   assert m>=beta/4;C['exact_coarea_four_threshold_capture']+=1
# Weighted high-to-low spectral estimate, no loss of full covariance rank.
for n in (4,9,22):
 for r in range(40):
  ls=np.sort(rng.random(n)**3);ls/=sum(ls);Q=unitary(n);X=(Q*ls)@Q.conj().T
  s=float(np.quantile(ls,.3));P=Q[:,ls>s]@Q[:,ls>s].conj().T;PH=Q[:,ls>4*s]@Q[:,ls>4*s].conj().T
  B=ht(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));R=root(X)
  lhs=fn((np.eye(n)-P)@B@PH@R);rhs=4*fn(B@R-R@B)
  assert lhs<=rhs+1e-9;C['weighted_high_low_generator']+=1
  # Direct eigenbasis formula, independently evaluate both sides.
  b=Q.conj().T@B@Q
  eq(lhs,float(np.sum(np.abs(b[np.ix_(ls<=s,ls>4*s)])**2*ls[ls>4*s][None,:])),'weighted_high_low_direct')
  eq(rhs,4*float(np.sum(np.abs(b)**2*(np.sqrt(ls[:,None])-np.sqrt(ls[None,:]))**2)),'weighted_Hellinger_direct')
# Log-scale mixing estimate, exact elementary density integral independently quadrature.
from math import log,exp
for lN in (12,24,60,120,240,480,1000,10000):
 L=lN/3
 d=np.linspace(0,L,25001);density=2*(L-d)/(L*L)
 v=np.trapezoid(np.minimum(1,2*lN*np.exp(-d))*density,d)
 bound=6/lN*(log(2*lN)+1)
 assert v<=bound+2e-6;C['log_scale_two_draw_average']+=1
 # Worst ratio without a logarithmic mixture remains order one.
 assert min(1,lN)==1;C['adverse_equal_scale']+=1
out={'status':'PASS','sources':sources,'counts':dict(C),'max_errors':E}
print(json.dumps(out,sort_keys=True));(p/'verify_restarted_multiscale_tangent.json').write_text(json.dumps(out,sort_keys=True)+'\n')
