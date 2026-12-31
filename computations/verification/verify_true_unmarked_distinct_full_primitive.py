if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""Directed literal bounds plus direct finite quadratic Gauss and complete primitive cross-checks."""
from fractions import Fraction as Q
import numpy as np,itertools as it,math,json
from collections import Counter
cc=Counter();mx={};rng=np.random.default_rng(62504302)
def ck(v,k):
 if not v:raise AssertionError(k)
 cc[k]+=1
def near(x,y,k,tol=4e-9):
 e=float(np.max(abs(np.asarray(x)-np.asarray(y))));mx[k]=max(mx.get(k,0.),e);ck(e<tol*(1+np.max(abs(np.asarray(y)))),k)
L=np.array([[3,-4],[-2,3]],dtype=int)
def det(X,Y):return int(X[0])*int(Y[1])-int(X[1])*int(Y[0])
def ad(W):return np.array([[W[1,1],-W[0,1]],[-W[1,0],W[0,0]]],dtype=int)
def fix(d):
 A=np.linalg.matrix_power(L,d)-np.eye(2,dtype=int);h=abs(det(A[:,0],A[:,1]));B=ad(A);S={(0,0)};qq=[(0,0)]
 while qq:
  t=qq.pop()
  for v in B.T:
   y=tuple((np.array(t)+v)%h)
   if y not in S: S.add(y);qq.append(y)
 ck(len(S)==h,'full-actual-winding-subgroup-enumerated')
 return h,np.array(sorted(S)),A
def qvec(N,m,X,h):
 A=np.linalg.matrix_power(L,m)-np.eye(2,dtype=int);n=X@A.T
 ck(np.all(n%h==0),'integer-return-winding-nonperiodic-input-guard')
 n=n//h; nums=[(N*(int(a)*int(b)*h+det(np.array([a,b]),x)))%(2*h) for (a,b),x in zip(n,X)]
 return np.exp(2j*np.pi*np.array(nums)/(2*h))
for d in range(1,5):
 h,X,Ad=fix(d)
 for k in (1,2,3):
  m=k*d;Am=np.linalg.matrix_power(L,m)-np.eye(2,dtype=int)
  for N in (3,5,7,9,13):
   q=qvec(N,m,X,h);z=len(X)
   rad=np.all(((k*N)*X)%h==0,axis=1).sum()
   ck(rad<=(k*N)**2,'actual-radical-size-vs-kN-torsion')
   for _ in range(20):
    i,j=rng.integers(z,size=2);v=X[i];w=X[j]
    nij=((Am@v)//h);nid=((Ad@v)//h)
    ck((det(nij,w)-k*det(nid,w))%h==0,'restricted-full-geometric-winding-polarization')
    y=(v+w)%h; qsum=qvec(N,m,np.array([y]),h)[0]
    near(qsum/(q[i]*q[j]),np.exp(2j*np.pi*((N*det(nij,w))%h)/h),'true-bare-quadratic-polarization-sign')
   for f in [(0,0),(1,0),(0,1),(3,-7),(12,27)]:
    phase=np.exp(2j*np.pi*((X@f)%h)/h)
    val=abs(np.dot(q,phase))**2
    ck(val<h*rad+5e-7*max(1,h*rad),'full-translated-character-Gauss-robust-high-multiplicity')
    ck(min(abs(val),abs(val-h*rad))<3e-7*max(1,h*rad),'quadratic-Gauss-either-zero-or-saturates-true-radical')
# Exact four clocks, explicit monotonic envelope and tent normalization.
def W(t): return max(Q(0),4-16*abs(t-Q(3,2)))**2
wv=sum((W(Q(5*k,41)) for k in (11,12,13,14)),Q(0));ck(wv==Q(35648,1681),'four-actual-Pell-weights')
ck(wv*(1-Q(28*22,7*10000))**2>Q('20.8348'),'direct-all-32-native-raw-lower')
for N in list(range(5,160,4))+[41**2]:
 actual=sum((Q(m,N*N)*W(Q(m,N)) for m in range(5*N//4,7*N//4+2)),Q(0))
 ck(actual==4-Q(16*N-12,N**3),'all-tent-clock-sum-and-odd-seam')
def pow_lower(x,k):return sum((x**j/math.factorial(j) for j in range(k+1)),Q(0))
for m,cap in [(52,Q(5,10**5)),(2101,Q(1,10**30))]:
 ck(Q(8,5)*m**3/cap<pow_lower(Q(43,100)*m,120),'rational-full-proper-sum-exponential-envelope')
 ck(Q(2*m)/(Q(1,10**16) if m==52 else Q(1,10**30))<pow_lower(Q(86,100)*m,120),'rational-full-proper-square-envelope')
ck(6*Q(5,10**5)+Q(3,41)*Q(5,10**5)**2+8*Q(1,10**16)<Q(1,1000),'unmarked-signed-primitives-endpoint')
for n in range(1,33):
 N=41**n;ck(Q(1151,1000)*N/10**80<Q(2,1000),'all-literal-per-step-Wiener-budget')
# True metaplectic generated raw target at first tower dimension by two independent evaluations.
N=41;j=np.arange(N);x,y=np.meshgrid(j,j,indexing='ij')
M=np.exp(2j*np.pi*((-(3*x*x-2*x*y+3*y*y)*pow(8,-1,N))%N)/N)/np.sqrt(N)
near(M@M.conj().T,np.eye(N),'actual-first-literal-bare-Conway-matrix-unitary')
u=np.linalg.eigvals(M)
z=0.;zp=Q(0)
for m in range(1,2*N+1):
 p=np.trace(np.linalg.matrix_power(M,m))
 near(sum(u**m),p,'two-independent-first-literal-bare-traces')
 v=(N if m%5==0 else 1);near(abs(p)**2,v*v,'actual-first-literal-bare-winding-Pell-trace-square')
 z+=float(W(Q(m,N)))*abs(p/N)**2;zp+=W(Q(m,N))*Q(v*v,N*N)
near(z,float(zp),'first-literal-bare-full-clock-sum-direct-and-rational')
# Synthetic true cyclic invariance, primitive-only subtotal subtracting proper shores; invalid comparator flagged.
for lens in ((1,2,4,4),(1,3,6,6),(1,1,7,7,7),(1,2,4,8,8)):
 m=max(lens)
 for _ in range(20):
  t=rng.normal(size=len(lens))+1j*rng.normal(size=len(lens));arr=np.repeat(t,lens);lab=np.repeat(np.arange(len(lens)),lens);valid=np.repeat(np.array(lens)==m,lens);outside=np.sum(arr[~valid]);diff=abs(arr.sum()-outside)**2-m*np.sum(abs(arr[valid])**2)
  exact=np.sum((arr[:,None]*arr[None,:].conj())*((lab[:,None]!=lab[None,:])&valid[:,None]&valid[None,:]))
  near(exact,diff,'every-distinct-primitive-pair-on-both-full-shores')
  if abs(abs(arr.sum())**2-m*sum(abs(arr[valid])**2)-diff)>.01:cc['wrongly-including-proper-shore-cross-terms-detected']+=1
print(json.dumps(dict(source='c55e864cb613119853978ec318f20ee713098cce37d24e3bb4e489bc91bc3390',status='PASS',checks=dict(cc),total=sum(cc.values()),max_errors=mx),indent=2,sort_keys=True))
