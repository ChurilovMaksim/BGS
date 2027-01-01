if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import numpy as np
import json,random,math
from fractions import Fraction as Q
from collections import Counter
rng=np.random.default_rng(2027010160);r=random.Random(60);C=Counter()
# Pauli traceless normalized Hilbert basis: bracket vector proportional to cross.
# Generic covariance bilinear F(X,Y) =4(TrX TrY−Tr(XY)); exact integer PSD tests.
def matmul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A):return sum(A[i][i] for i in range(len(A)))
def tp(A):return list(map(list,zip(*A)))
def add(A,B):return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def mul(q,A):return [[q*x for x in a] for a in A]
def F(X,Y):return 4*(tr(X)*tr(Y)-tr(matmul(X,Y)))
def conj(U,X):return matmul(matmul(U,X),tp(U))
I=[[1,0,0],[0,1,0],[0,0,1]];U=[[0,-1,0],[1,0,0],[0,0,1]];V=[[1,0,0],[0,0,-1],[0,1,0]]
def L(X):return mul(Q(1,5),add(X,add(add(conj(U,X),conj(tp(U),X)),add(conj(V,X),conj(tp(V),X)))))
for _ in range(90):
 A=[[r.randrange(-3,4) for _ in range(3)] for _ in range(3)];B=[[r.randrange(-3,4) for _ in range(3)] for _ in range(3)];X=matmul(A,tp(A));Y=matmul(B,tp(B));assert F(L(X),Y)==F(X,L(Y));C['exact_symmetric_F_transfer']+=1
 xs=[X]
 for j in range(12):xs.append(L(xs[-1]))
 for J in range(2,7):
  a=Q(0)
  for j,k in product(range(J),repeat=2):assert F(xs[j],xs[k])==F(X,xs[j+k]);a+=F(xs[j],xs[k]);C['exact_F_convolution']+=1
  assert a<=J*sum(F(X,y) for y in xs[:2*J]);C['multiplicity_nonnegative']+=1
# Wick fourth fluctuation identity for real vectors Q_ij = cross product of
# coefficient vectors, and coherent-mean example with only one Gaussian leaf.
for d in range(1,6):
 for _ in range(35):
  B=rng.integers(-2,3,(d,3));R=np.array(U);Bg=B@R.T;Qs=np.cross(B[:,None,:],Bg[None,:,:]);mu=sum(Qs[i,i] for i in range(d));e=sum(np.dot(Qs[i,j],Qs[k,l])*(int(i==j and k==l)+int(i==k and j==l)+int(i==l and j==k)) for i,j,k,l in product(range(d),repeat=4))
  var=e-np.dot(mu,mu);amp=np.sum(Qs*Qs);assert var==amp+sum(np.dot(Qs[i,j],Qs[j,i]) for i,j in product(range(d),repeat=2)) and 0<=var<=2*amp;C['wick_coherent_mean']+=1
# Counterexample to inferring noncollapse with no Hellinger hypothesis:
# identical rank-one Gaussian directions commute independently, a rotated leaf does not.
a=np.array([1.,0,0]);b=np.array(U)@a;assert np.linalg.norm(np.cross(a,a))==0 and np.linalg.norm(np.cross(a,b))==1;C['noninvariance_adverse']+=1
# Exact rational restart on two-state symmetric lazy permutation; projected
# top cut captures lagged weighted prefixes, arbitrary projection can fail.
for p in (Q(1,5),Q(1,3),Q(2,5)):
 for alpha in (Q(1,10),Q(1,4),Q(1,2)):
  for seed0 in (Q(1,10),Q(1,3),Q(3,4),Q(9,10)):
   # L([x,1-x])=[(1-2p)x+p, ...]; solve geometric restart.
   x=(alpha*seed0+(1-alpha)*p)/(1-(1-alpha)*(1-2*p));top=0 if x>=Q(1,2) else 1
   leak=1-x if top==0 else x;seq=[seed0]
   for _ in range(10):seq.append((1-2*p)*seq[-1]+p)
   for J in range(1,10):
    ws=[(1-alpha)**j for j in range(J)];leaks=[(1-y if top==0 else y) for y in seq[:J]];assert sum(w*y for w,y in zip(ws,leaks))<=leak*sum(ws);C['weighted_restart_prefix_capture']+=1
   other=1-top;other_leak=1-leak;leak_seed_other=seed0 if other==1 else 1-seed0;assert leak_seed_other>=other_leak;C['arbitrary_projector_adverse']+=1
# Exact bracket covariance/directional bounds for Euclidean normalized Pauli.
for _ in range(70):
 A=rng.normal(size=(4,3));B=rng.normal(size=(5,3));X=A.T@A;Y=B.T@B;V=np.cross(A[:,None,:],B[None,:,:]).reshape(-1,3)*2;Omega=V.T@V
 assert abs(np.trace(Omega)-4*(np.trace(X)*np.trace(Y)-np.trace(X@Y)))<1e-10
 assert np.linalg.eigvalsh(Omega)[-1]<=4*min(np.linalg.eigvalsh(Y)[-1]*np.trace(X),np.linalg.eigvalsh(X)[-1]*np.trace(Y))+1e-10;C['independent_covariance_diffuseness']+=1
for n in (10**4,10**6,10**8,10**12):
 l=math.log(n);d=np.linspace(0,l/3,10001);density=2*(l/3-d)/(l/3)**2;v=np.minimum(1,l*np.exp(-d))*density;q=(d[1]-d[0])*(v[1:]+v[:-1]).sum()/2;assert q<=12*math.log(l)/l;C['logscale_mixture_rate']+=1
print(json.dumps({'status':'PASS','counts':dict(C),'total':sum(C.values())},sort_keys=True))
