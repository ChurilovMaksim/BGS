"""Finite independent controls, not substitutes for analytic/imported theorem proofs."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import comb,pi
from random import Random
import sympy as sp, numpy as np
if not __debug__:raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
rng=Random(15731582)
# 1573 exact circular potential in turns (2pi factored out), ordered Hessian and short-rank sign.
rank=0
for N in range(3,15):
 for _ in range(20):
  x=sorted(Q(a,1000) for a in rng.sample(range(1000),N));g=[Q(2*(2*a-N+1),2)-2*N*x[a]+2*sum(x) for a in range(N)]
  # derivative sum of psi(x)=x(1-x) on pair gaps.
  gg=[sum((1-2*(x[a]-x[b])) if b<a else (-1+2*(x[b]-x[a])) for b in range(N) if a!=b) for a in range(N)]
  assert g==gg
  for a,b in combinations(range(N),2):
   d=x[b]-x[a]; k=b-a; assert g[b]-g[a]==2*k-2*N*d
   if d>Q(1,2):assert 2*(N-k)-2*N*(1-d)==-(g[b]-g[a])
   rank+=1
# 1574 active gap L1 with stationary labels and integer falling factorial monotonicity.
loop=0
for N in range(1,30):
 for n in range(1,N+1):
  weights=[rng.randrange(1,20) for _ in range(n)]; h=[Q(N*a,sum(weights)) for a in weights]
  assert sum(abs(x-1) for x in h)+N-n==2*sum(max(x-1,0) for x in h); loop+=1
for x in range(30):assert x*(x-1)<=2*(x>=2)+x*(x-1)*(x-2)
# 1575 exact magnetic Hermitian pencil identity, complex rational matrices.
pencil=0
for n in (2,3,4,5):
 for _ in range(5):
  A=sp.zeros(n);V=sp.diag(*[sp.Rational(rng.randrange(-7,8),5) for _ in range(n)]);t=sp.Rational(rng.randrange(-5,6),100);e=sp.Rational(1,20);I=sp.eye(n)
  for i,j in combinations(range(n),2):A[i,j]=rng.randrange(-2,3)+sp.I*rng.randrange(-2,3);A[j,i]=sp.conjugate(A[i,j])
  H=V+e*A;B=I+e**2*A*A; assert sp.simplify(H-t*(I-V*e*A)-H*(I+t*e*A)+t*B)==sp.zeros(n)
  pnum=(1-sp.I*t)*(I+sp.I*V)*(I+sp.I*e*A)-(1+sp.I*t)*(I-sp.I*V)*(I-sp.I*e*A)
  assert sp.simplify(pnum-2*sp.I*(H-t*(I-V*e*A)))==sp.zeros(n);pencil+=1
# 1576/77 exact density mixture triangular transform integral for rational densities.
t=sp.symbols('t'); w1=16*(4*t-5)**2;w2=16*(7-4*t)**2
assert sp.integrate(w1,(t,sp.Rational(5,4),sp.Rational(3,2)))+sp.integrate(w2,(t,sp.Rational(3,2),sp.Rational(7,4)))==sp.Rational(8,3)
def mixval(m):
 m=sp.Rational(m);s=0
 for lo,hi,w in [(sp.Rational(5,4),sp.Rational(3,2),w1),(sp.Rational(3,2),sp.Rational(7,4),w2)]:
  z=min(max(m,lo),hi);s+=sp.integrate(w*t,(t,lo,z))+sp.integrate(w*m,(t,z,hi))
 return s
assert (mixval(Q(9,10))+mixval(Q(11,10)))/2==sp.Rational(8,3)
assert (mixval(0)+mixval(2))/2<sp.Rational(8,3)
# 1578 Newton fixed right-inverse replay on nonnative near clock.
ng=np.random.default_rng(1578);N=127;q=5;orig=2*pi*np.arange(N)/N+ng.uniform(-.1,.1,N)/N; m=np.arange(1,q+1)
def F(x):
 p=np.exp(1j*m[:,None]*x).sum(axis=1)/m;return np.r_[sum(x),np.column_stack((p.real,p.imag)).ravel()]
def Jac(x):return np.vstack([np.ones(len(x)),np.stack((-np.sin(m[:,None]*x),np.cos(m[:,None]*x)),axis=1).reshape(2*q,len(x))])
mov=orig.copy();mov[1]=mov[0]+1e-10;J=Jac(orig[2:]);R=J.T@np.linalg.inv(J@J.T);target=F(orig); y=np.zeros(2*q+1)
for _ in range(10):
 cur=mov.copy();cur[2:]+=R@y;err=F(cur)-target;y-=err
assert np.max(np.abs(F(cur)-target))<1e-9 and abs(cur[1]-cur[0]-1e-10)<1e-12
# 1579 exact Q(sqrt2) projected integer winding signs and norm obstruction.
B=sp.Matrix([[3,4],[2,3]]);la=3+2*sp.sqrt(2);pu=(B-sp.eye(2)/la)/(la-1/la);ps=sp.eye(2)-pu;wind=0
for t0 in (1,2,4):
 for x,y0 in product(range(-2,3),repeat=2):
  l=sp.Matrix([x,y0]);b=-pu*l;d=B**t0*ps*l;assert all(sp.simplify(z)==0 for z in B**t0*b-d+B**t0*l);wind+=1
  if x or y0: assert x*x-2*y0*y0!=0
# 1580 exact dual character pairing and backwards bijection over composite moduli.
A=(3,4,2,3);inv=(3,-4,-2,3)
def mv(A,a,n):return ((A[0]*a[0]+A[1]*a[1])%n,(A[2]*a[0]+A[3]*a[1])%n)
def sig(a,b,n):return (a[0]*b[1]-a[1]*b[0])%n
chars=0
for n in (3,5,9,15):
 vals=list(product(range(n),repeat=2))
 for a,b in product(vals,repeat=2):assert sig(mv(inv,a,n),b,n)==sig(a,mv(A,b,n),n);chars+=1
vals=list(product(range(3),repeat=2));outs=set()
for seq in product(vals,repeat=3):
 z=[tuple((u-v)%3 for u,v in zip(mv(inv,seq[j+1],3),seq[j])) for j in range(2)];outs.add((seq[-1],*z))
assert len(outs)==729
# 1581 exact sum-by-parts kernel difference algebra, finite support rational sequences.
g=[Q(0),Q(1,3),Q(-2,7),Q(4,5),Q(0),Q(0)];z=sp.symbols('z');G=sum(sp.Rational(a)*z**i for i,a in enumerate(g));delta=[g[i]-(g[i-1] if i>=1 else 0) for i in range(len(g))];delta2=[delta[i]-(delta[i-1] if i>=1 else 0) for i in range(len(g))];assert sp.expand((1-z)**2*G-sum(sp.Rational(a)*z**i for i,a in enumerate(delta2)))==0
# 1582 all action residue classes, exact cyclic frequency disjointness.
res=0
for d in (1,3,40,41,42,1680,1681,1682,68920,68921,100000):
 K=1
 while 41**K<=d:K+=1
 Qd=3*41**K;tar={pow(41,n,Qd) for n in range(K)};pm=tar|{(-a)%Qd for a in tar};assert len(pm)==2*K
 for n in range(K+8):
  a=pow(41,n,Qd);assert (2*a)%Qd not in pm|{0}
  if n>=K:assert a not in pm|{0}
  res+=1
# Smooth cutoff derivative/numeric sinc conditional heat-bath guard omitted from exact counts.
print('PASS rank pairs',rank,'loop L1',loop,'magnetic pencils',pencil,'mixture integral and near-clock corrected moments',np.max(np.abs(F(cur)-target)),'winding signs',wind,'Weyl characters',chars,'gate bijections',len(outs),'smooth difference algebra','fixed residues',res)
