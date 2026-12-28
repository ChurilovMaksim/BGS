"""Independent finite tests for a246d19e and f024263f, no simulation of the map."""
import sys
if not __debug__:raise SystemExit('REFUSED: optimized interpreter')
import numpy as np,math,itertools as it,random,json
from scipy.linalg import expm
from scipy.optimize import linear_sum_assignment
rg=random.Random(921);rng=np.random.default_rng(20261230);C={}
def add(k,num=1):C[k]=C.get(k,0)+int(num)
def ck(x,s):
 if not x:raise ValueError(s)
def adj(x):return x.conj().T
def U(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q*np.exp(-1j*np.angle(np.diag(r)))
def comm(a,b):return a@b@adj(a)@adj(b)
# Exact integer partial-sum commutators including ties and zeros, both signs.
for n in range(2,31):
 for tr in range(19):
  xs=[rg.randrange(-12,13) for _ in range(n-1)];xs+=[-sum(xs)];cap=max(map(abs,xs));rem=xs[:];yo=[];s=0
  while rem:
   choices=[i for i,x in enumerate(rem) if s*x<=0]
   ix=rg.choice(choices);v=rem.pop(ix);s+=v;yo.append(v);ck(abs(s)<=cap,'running sign cap')
  p=np.r_[0,np.cumsum(yo)];off=int(np.argmin(p))%n
  a=yo[off:]+yo[:off];t=np.cumsum(a)
  ck(min(t)>=0 and max(t)<=2*cap and t[-1]==0,'rotated positive')
  D=np.diag(np.sqrt(t[:-1]),1);X=D-D.T;Y=1j*(D+D.T)/2
  ck(np.linalg.norm(X@Y-Y@X-1j*np.diag(a))<1e-10,'shift Lie bracket');add('projective_Lie_exact_spectra')
  if tr<2:
   delta=.001;e=math.sqrt(delta/max(1,cap));v=comm(expm(e*X),expm(e*Y));T=expm(1j*e*e*np.diag(a))
   ck(np.linalg.norm(v-T,2)<20*delta**1.5,'second-order exp residual');add('group_commutator_approximants')
# Degenerate eigen-angle matching and the harmless sqrt N Frobenius price.
for n in (2,3,7,17,31):
 for trial in range(10):
  a=U(n);b=U(n);u0=a@np.diag(np.exp(2j*np.pi*rng.integers(0,4,size=n)/4))@adj(a)
  delta=1e-5;v0=u0@b@np.diag(np.exp(1j*delta*rng.random(n)))@adj(b)
  x=np.linalg.eigvals(u0);y=np.linalg.eigvals(v0);cost=np.abs(x[:,None]-y[None,:])**2
  i,j=linear_sum_assignment(cost)
  ck(cost[i,j].sum()<=np.linalg.norm(u0-v0)**2+1e-14 and np.max(np.sqrt(cost[i,j]))<=math.sqrt(n)*delta+1e-10,'all eigenphases once');add('whole_spectrum_matchings')
# Quadratic normalized character bound and obstruction from unsmoothed atomic support.
for n in (2,3,4):
 for t in (1,2,3):
  u=U(n);v=U(n);g=adj(u)@v;A=np.kron(g,g.conj())
  # Eigenvalue product, not an exponentially large tensor array.
  ev=np.linalg.eigvals(A);q=ev
  for _ in range(t-1):q=np.ravel(np.multiply.outer(q,ev))
  ck(abs(q.mean()-abs(np.trace(g)/n)**(2*t))<2e-10,'normalized translated character')
  add('finite_character_normalizations')
print(json.dumps({'status':'PASS','coverage':C},sort_keys=True))
