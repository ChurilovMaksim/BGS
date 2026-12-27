"""Finite exact or numerical scoped verification, not the analytic theorem."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from math import isqrt, floor
import numpy as np
# Native signed score magnitudes and dominant pinned trace derivative.
def R(k): return {0:4,1:2,7:-2,6:-1,8:-1}.get(abs(k),0)
g={}
for k in range(-9,10):
 for c in (-1,0,1):
  z=(2000*(abs(k)==7)+100*R(k)-400*(k==0),5*(R(k+1)-R(k-1))) if c==0 else (-3*(-1)**k*R(k),-4*c*(-1)**k*R(k))
  if z!=(0,0):g[k,c]=tuple(int(a) for a in z)
assert g[7,0]==g[-7,0]==(1800,0)
total=sum(F(isqrt((a*a+b*b)*10**8)+1,40000000) for a,b in g.values())
assert total<F(117,100)
for v in [7,-7]:
 u=(v*pow(2,-1,41)%41,-v%41)
 Tu=((3*u[0]+2*u[1])%41,(4*u[0]+3*u[1])%41)
 assert ((u[0]-Tu[0])%41,(u[1]-Tu[1])%41)==(v%41,0)
 k=(u[0]*Tu[1]-u[1]*Tu[0])%41*pow(2,-1,41)%41
 assert k in (4,37)
assert F(8,41)>F(1,6) and F(8,41)<F(1,2) # sine(8pi/41)>.5
assert F(72,100)-16*41**2*F(41,10**80)>0
assert F(19600,1681)>F(8,3)
# Independent small exact affine-set controls (toy N=3,5, not a physical large-N simulation).
Rmat=((3,4),(2,3))
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def app(A,t):return tuple(sum(A[i][j]*t[j] for j in range(2)) for i in range(2))
def frac(x):return x-floor(x)
def mod1(x):return tuple(frac(a) for a in x)
def trans(x,y):return mod1(tuple(a+b for a,b in zip(x,y)))
def allfibres(N,m):
 Rt=((1,0),(0,1))
 for j in range(m):Rt=mul(Rt,Rmat)
 D=tuple(tuple(Rt[i][j]-(i==j) for j in range(2)) for i in range(2))
 det=D[0][0]*D[1][1]-D[0][1]*D[1][0];delta=abs(det)
 J=((F(D[1][1],det),F(-D[0][1],det)),(F(-D[1][0],det),F(D[0][0],det)))
 out={}
 for a in range(N):
  for b in range(N):
   pts={mod1(app(J,(F(a,N)+i,F(b,N)+j))) for i in range(delta) for j in range(delta)}
   assert len(pts)==delta
   assert all(mod1(app(D,x))==(F(a,N),F(b,N)) for x in pts)
   out[a,b]=pts
 return out
for N in (3,5):
 K={(F(a,N),F(b,N)) for a in range(N) for b in range(N)}
 S=set()
 for m in (1,2):
  f=allfibres(N,m)
  for h,pts in f.items():
   assert {trans(x,(F(1,2),F(0))) for x in pts}==pts
   assert len(pts&K)<=N*N
   S.update(pts)
 assert K<=S and {mod1(app(Rmat,x)) for x in S}==S
 assert all(trans(x,a) in S for x in S for a in K)
 print("exact affine test N",N,"grid union",len(S),"decks over m=1,2",2*N*N)
# Numerical bounded analytic interpolation/equivariance toy model (not a native proof).
N=3
fib=allfibres(N,1); SS=sorted(set().union(*fib.values()))
xs=np.array(SS,dtype=float);Es=np.exp(2j*np.pi*xs)
rng=np.random.default_rng(20261227)
H0=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));H0=(H0+H0.conj().T)/2;H0/=np.linalg.norm(H0,2)
Z=np.diag(np.exp(2j*np.pi*np.arange(N)/N));Shift=np.roll(np.eye(N),-1,axis=0)
Ws={(a,b):np.linalg.matrix_power(Z,-b)@np.linalg.matrix_power(Shift,a) for a in range(N) for b in range(N)}
grid={(F(a,N),F(b,N)):(a,b) for a in range(N) for b in range(N)}
vals=np.array([Ws[grid[x]]@H0@Ws[grid[x]].conj().T if x in grid else np.zeros((N,N),complex) for x in SS])
def interp(x):
 dd=np.sum(abs(np.exp(2j*np.pi*x)-Es)**2,axis=1)
 ix=np.argmin(dd)
 if dd[ix]<1e-27: return vals[ix]
 # log products excluding i then normalize; exactly p_i proportional to 1/dd_i away from grid.
 w=(1/dd);w/=sum(w)
 return np.einsum("i,ijk->jk",w,vals)
def cov(x):
 return sum(W.conj().T@interp(x+np.array(v)/N)@W for v,W in Ws.items())/(N*N)
maxnorm=0;maxerr=0
for _ in range(20):
 x=rng.random(2);h=cov(x);maxnorm=max(maxnorm,np.linalg.norm(h,2))
 for v,W in Ws.items():
  maxerr=max(maxerr,np.linalg.norm(cov(x+np.array(v)/N)-W@h@W.conj().T,2))
assert maxnorm<=1+1e-12 and maxerr<1e-12
assert max(np.linalg.norm(cov(np.array(x,float))-v,2) for x,v in zip(SS,vals))<1e-12
print("toy interpolation covariance maxerr",maxerr,"real-axis maxnorm",maxnorm)
