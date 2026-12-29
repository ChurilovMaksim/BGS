"""Fresh finite exact chronology and Haar-covariance orientation, followed
by direct vectorization/truncated-Haar-quadratic diagnostics."""
from fractions import Fraction as Q
import itertools,math,json
import numpy as np
from collections import Counter
cnt=Counter()
def eye():return [[Q(i==j) for j in range(3)] for i in range(3)]
def mm(a,b):return [[sum(x*y for x,y in zip(s,col)) for col in zip(*b)] for s in a]
def tr(a):return sum(a[i][i] for i in range(3))
def trans(a):return [list(q) for q in zip(*a)]
def parity(s):return (-1)**sum(s[i]>s[j] for i in range(3) for j in range(i+1,3))
G=[]
for p in itertools.permutations(range(3)):
 for s in itertools.product([-1,1],repeat=3):
    if parity(p)*math.prod(s)==1:G.append([[Q(s[i] if p[i]==j else 0) for j in range(3)] for i in range(3)])
def rot(w,x,y,z):
 l=w*w+x*x+y*y+z*z
 return [[Q(p,l) for p in row] for row in ((w*w+x*x-y*y-z*z,2*(x*y-z*w),2*(x*z+y*w)),(2*(x*y+z*w),w*w-x*x+y*y-z*z,2*(y*z-x*w)),(2*(x*z-y*w),2*(y*z+x*w),w*w-x*x-y*y+z*z))]
for h in ((1,2,-1,3),(3,3,7,-4),(-5,2,1,-1)):
 U=rot(*h);P=[eye()]
 for _ in range(13):P.append(mm(P[-1],U))
 for l in (1,2,4):
  V=P[l]; chi=[tr(mm(trans(V),g)) for g in G];weights=[1+3*x for x in chi]
  assert sum(weights)==24
  for m in range(l,14):
   a=P[m-l];tail=[mm(a,g) for g in G]
   avg=[[sum(w*g[i][j] for w,g in zip(weights,tail))/24 for j in range(3)] for i in range(3)]
   assert avg==P[m]
   cov=sum(z*tr(t) for z,t in zip(chi,tail))/24
   assert 3*cov==tr(P[m])
   cnt['exact_all_coordinate_short_prefix_tails']+=9
   cnt['exact_same_draw_prefix_tail_covariances']+=1
# Directly test the nontrivial transpose in Meckes quadratic reduction and
# the ambient 2R-Lipschitz comparison. Distributional estimates in paper
# rely on the cited theorem, not these finite numerical tests.
rng=np.random.default_rng(41180)
for n in (2,3,5,7):
 hs=[]
 for j in range(n):
    for k in range(j+1,n):
       a=np.zeros((n,n),complex);a[j,k]=a[k,j]=1/math.sqrt(2);hs.append(a)
       b=np.zeros((n,n),complex);b[j,k]=1j/math.sqrt(2);b[k,j]=b[j,k].conjugate();hs.append(b)
 for j in range(1,n):
    diag=np.zeros(n);diag[:j]=1;diag[j]=-j;hs.append(np.diag(diag/math.sqrt(j*(j+1))))
 d=len(hs);assert d==n*n-1
 a=rng.normal(size=(d,d));a/=np.linalg.norm(a)
 B=math.sqrt(d)/n*sum(a[i,j]*np.kron(hs[j].T,hs[i]) for i in range(d) for j in range(d))
 assert np.linalg.norm(B-B.conj().T)<1.e-14 and np.linalg.norm(B)<=1
 last=None
 for _ in range(24):
    u,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    U=u*(np.diag(r)/abs(np.diag(r))).conj()
    X=math.sqrt(n)*U.reshape(-1,order='F')
    O=np.array([[np.trace(x@U@y@U.conj().T).real for y in hs] for x in hs])
    qv=(X.conj()@B@X).real
    assert abs(qv-math.sqrt(d)*np.sum(a*O))<2.e-13
    if last:
     xp,fp,rp=last
     R=max(rp,np.linalg.norm(B@X))
     assert abs(qv-fp)<=2*R*np.linalg.norm(xp-X)+1e-14
    last=(X,qv,np.linalg.norm(B@X));cnt['quadratic_reduction_and_Lipschitz_checks']+=1
print(json.dumps(dict(status='PASS',**cnt),sort_keys=True))
