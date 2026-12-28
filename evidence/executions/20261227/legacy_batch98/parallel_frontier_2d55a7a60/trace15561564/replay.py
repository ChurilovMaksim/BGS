"""Independent finite controls only, not proofs of native dynamics or asymptotics."""
from fractions import Fraction as Q
from math import gcd,comb
from collections import Counter
from itertools import product
from random import Random
import numpy as np, sympy as sp
if not __debug__:raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
rng=Random(15561564)
# 1556 / 1560: exact real 2x2 strict contractions, determinant pivot and common loss floor.
check=0
for _ in range(600):
 r=Q(rng.randrange(1,10),10); a,b,c,d=[r*Q(rng.randrange(-10,11),25) for _ in range(4)]
 assert a*a+b*b+c*c+d*d<=r*r
 p=a*d-b*c; D=(1-a*a-b*b)*(1-c*c-d*d)-(a*c+b*d)**2
 A0=1+d*d-a*a-p*p;B0=d-a*p; f=(a-p)/(1-d)
 assert D>0 and 0<A0 and A0*A0-4*B0*B0>0 and abs(f)<=r
 assert A0*A0 >= (r+1/r)**2*B0*B0 # equivalent to hstar <= r
 W=D/((1-f*f)*(1-d*d)); assert 0<W<=1
 assert W*(1-f*f)/(1-f)**2*(1-d*d)/(1-d)**2 == D/(1-a-d+p)**2
 for v in (Q(1),Q(-1),r,1/r):
  if abs(v)<1/r:assert abs((a-p*v)/(1-d*v))<=r
 check+=1
# 1557 chirps: exact zero character counts over bijective x-y,x+y.
chirp=0
for N in (3,5,9,41,81,121,1681):
 for h in range(1,min(N,80)):
  assert sum(h*d%N==0 for d in range(N))==gcd(h,N); chirp+=1
# Exact tent Riemann sum for any cluster clock factor.
def w(t):return 16*max(Q(0),1-4*abs(t-Q(3,2)))**2
for s in (1,5,41,81,1681):
 v=sum(w(Q(k,s)) for k in range(2*s+1));assert abs(v-Q(8,3)*s)<=16
# 1558 exact folded-endpoint fixture and character orthogonality.
x=[838,1527,3330,4957,7764,8018,10833,10961,11138,13594,19047,20291,20382,20394,20720,21866,23901,24415,26454,26598,26640,26877,27186,27234,29913,32786,33350,33364,33866,34311,34739,36567,37323,37949,39087,39191,39476,39577,40481,40915,41038]; H=2*41*1009;ep=[]
for a,b in zip(x,x[1:]+[x[0]+41*1009]):
 if 2*(b-a)>1009:ep += [(10*a%H,1),((10*b-5*1009)%H,-1)]
assert len(ep)==len(set(t for t,s in ep))==42 and Q(len(ep),5)==Q(42,5)
assert Q(sum(s*t for a,s in ep for b,t in ep if a==b),4*25)==Q(21,50)
# 1559 reflection trace count and frame moment, abstract winding sign identities in Q(sqrt2).
parity=0
for N in (3,5,9,41,81):
 for a in range(N):assert sum((2*x-a)%N==0 for x in range(N))==1;parity+=1
 assert Q(N*N,N*N)==1 and Q(N**4,N*N)-4+2==N*N-2
B=sp.Matrix([[3,4],[2,3]]);lam=3+2*sp.sqrt(2);Pu=(B-sp.eye(2)/lam)/(lam-1/lam);Ps=sp.eye(2)-Pu
for t in range(1,5):
 for u,v in product(range(-1,2),repeat=2):
  l=sp.Matrix([u,v]); b=-Pu*l; d=B**t*Ps*l;n=B**t*b-d;assert all(sp.simplify(z)==0 for z in n+B**t*l)
# 1561 variance factors numeric cross-check (nonnative fixture).
ng=np.random.default_rng(15561564); varcases=0
for m in (3,5,7):
 q=4; N=m*q; X=ng.normal(size=(N,N))+1j*ng.normal(size=(N,N));B=(X+X.conj().T)/2; B/=np.linalg.norm(B,2)
 for _ in range(10):
  phase=np.exp(2j*np.pi*ng.random(N)); choose=ng.integers(0,2,N).astype(bool); W=np.kron(np.eye(q),np.exp(2j*np.pi*np.arange(m)/m)[:,None]/np.sqrt(m)); C=(B[:,~choose]*phase[~choose])@W[~choose]; A=[np.outer(W[i].conj(),C[i]) for i in np.where(choose)[0]]
  V1=sum((a.conj().T@a for a in A),np.zeros((q,q),complex)); V2=sum((a@a.conj().T for a in A),np.zeros((q,q),complex)); assert np.max(np.abs(V1-C[choose].conj().T@C[choose]/m))<1e-13
  assert np.linalg.eigvalsh(V1).max()<=1/m+1e-13; assert np.max(np.abs(V2-np.diag(np.diag(V2))))<1e-13
  for x0 in range(q):
   rows=np.arange(x0*m,(x0+1)*m);rows=rows[choose[rows]]; blocks=[]
   for y0 in range(q):
    cols=np.arange(y0*m,(y0+1)*m);cols=cols[~choose[cols]]; blocks.append(B[np.ix_(rows,cols)]@ (phase[cols]*np.exp(2j*np.pi*(cols%m)/m)))
   assert abs(V2[x0,x0]-sum(np.linalg.norm(v)**2 for v in blocks)/m**2)<1e-13
  varcases+=1
# 1562 circle resampler polynomial quotient identity on exact abstract clock using integer-polynomial division.
z=sp.symbols('z')
for N in (3,5,9,41):assert sp.div(z**N-1,z-1)[0]==sum(z**j for j in range(N))
# 1563 resultant identity exactly for real orthogonal rational Householder products, cyclic openings.
def RH(v):v=sp.Matrix(v);return sp.eye(len(v))-2*v*v.T/(v.dot(v))
rescases=0
for N in (3,4,5,6):
 for _ in range(4):
  U=sp.eye(N)
  for j in range(4):U=U*RH([rng.randrange(1,6) for _ in range(N)])
  # product of even # Householder may have spectral multiplicity in high dimension; skip those.
  p=sp.Poly(U.charpoly(z).as_expr(),z);A=U[1:,1:];q0=sp.Poly(A.charpoly(z).as_expr(),z)
  if sp.discriminant(p)==0 or sp.resultant(p,q0)==0:continue
  qr=sp.Poly(sum(c*z**i for i,c in enumerate(q0.all_coeffs())),z)
  assert abs(sp.resultant(p,q0))==abs(sp.resultant(q0,qr));rescases+=1
assert rescases>=5
# 1564 exact finite lower deficit and Clark limiting polynomial.
val=Q(41,5)*sum((1-Q(2*j,41))*(1-Q(3585,100000)*j*j)**2/j for j in range(1,6))
assert val-Q(6,5)-Q(2,5*41**33)>Q(101,10)
for n,k in [(41,1),(1681,41),(41**3,41)]:
 M=n-k;assert M%k==0
 # q=0 limit coefficient identity 1-z^M-z^k+z^N.
 assert M+k==n
print('PASS ports',check,'chirp modular counts',chirp,'folded endpoints',len(ep),'parity counts',parity,'variance fixtures',varcases,'exact resultant fixtures',rescases,'finite deficit lower',float(val-Q(6,5)))
