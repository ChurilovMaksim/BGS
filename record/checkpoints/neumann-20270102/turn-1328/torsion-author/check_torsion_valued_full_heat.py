"""Finite actual cat arithmetic, crossed-product algebra and independent block-level recursion tests."""
from collections import Counter,defaultdict
from fractions import Fraction as Fr
from functools import lru_cache
import random, math, cmath,itertools,json,numpy as np
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1);ckc=Counter();adverse=set();genuine=[];rng=random.Random(631979)
def ck(x,m):
 if not x:raise ArithmeticError(m)
 ckc[m]+=1
def mul(A,B,n):return tuple((A[i//2*2]*B[i%2]+A[i//2*2+1]*B[2+i%2])%n for i in range(4))
Id=(1,0,0,1);T=(3,2,4,3)
def pw(A,h,N):
 R=Id
 while h:
  if h%2:R=mul(R,A,N)
  A=mul(A,A,N);h//=2
 return R
def act(A,w,n):return ((A[0]*w[0]+A[1]*w[1])%n,(A[2]*w[0]+A[3]*w[1])%n)
def wd(x,y):return x[0]*y[1]-x[1]*y[0]
def val(h):
 s=0
 while h%41==0:s+=1;h//=41
 return s
for n in (1,2,3,4,5,8,11,16,24):
 N=41**n
 for h in [rr*41**k for k in range(n) for rr in (1,2,3,5,7,10,17)]+[rng.randint(1,2*N) for _ in range(31)]:
  e=1 if h%5==0 else 5;D=41**min(n,1+val(h));q=N//D;S=pw(T,2*h,N);A=pw(S,e,N)
  ck(math.gcd(N,*(u-v for u,v in zip(A,Id)))==D,'actual 41-primary conductor independent of tame residue')
  ck(pw(S,q*e,N)==Id,'calibrating eq-th bare scalar')
  for r in range(1,13):
   d=math.gcd(N,*(x-y for x,y in zip(pw(S,r,N),Id)))
   ck(d==(1 if e>1 and r%e else 41**min(n,1+val(r*h))),'all 12 physical bare return powers')
  if q and q**4<=N:
   for _ in range(14):
    u=(rng.randrange(q),rng.randrange(q));v=(rng.randrange(q),rng.randrange(q))
    ck(wd((D*u[0],D*u[1]),(D*v[0],D*v[1]))%N==0,'native torsion Weyl commutativity')
    ck(act(A,(q*u[0],q*u[1]),N)==(q*u[0]%N,q*u[1]%N),'b^e commutes with full q-coordinate Weyl system')
    if n>=3:
     rho=n//3;shift=5*41**(n-1-rho);ck(q==1 or pw(T,shift,q)==Id,'large crossing shift preserves every growing torsion weight')
  if q==1 and e==5:adverse.add('using d_h=1 for the fifth harmonic')
# Actual normalized N=41 physical bare comb, including the relative size of every nontrivial grade and the order-five spectrum.
N=41;I=np.arange(N);x,y=np.meshgrid(I,I,indexing='ij');M=np.exp(2j*np.pi*((-pow(8,-1,N)*(3*x*x-2*x*y+3*y*y))%N)/N)/np.sqrt(N)
for h in range(1,13):
 B=np.linalg.matrix_power(M,2*h);e=5 if h%5 else 1;ze=np.trace(np.linalg.matrix_power(B,e))/N;B=B*cmath.exp(-1j*cmath.phase(ze)/e)
 ck(abs(abs(ze)-1)<1e-12 and np.max(abs(np.linalg.matrix_power(B,e)-np.eye(N)))<1e-12,'real full non-scalar return fifth power directly on comb')
 for k in range(0,N,3):
  for l in range(0,N,4):
   J=np.zeros((N,N),complex);J[I,(I+l)%N]=np.exp(2j*np.pi*((k*(I+l*pow(2,-1,N)))%N)/N)
   for j in range(e):
    v=abs(np.trace(J@np.linalg.matrix_power(B,j)))/N
    want=float((not k and not l)) if not j else 1/N
    ck(abs(v-want)<2e-13,'true e=5 homogeneous Gram and complete torsion Weyl trace test')
# The genuine physical finite q² torus. Derive the diagonal chirp from actual S^e modulo N, with no dense N×N matrix assumed.
for n,k,mult in [(4,1,1),(4,1,5),(5,1,17),(8,1,5),(8,2,5),(9,2,3)]:
 N=41**n;q=41**k;D=N//q;h=mult*41**(n-1-k);e=5 if h%5 else 1;S=pw(T,2*h*e,N);B=tuple(((x-y)//D)%q for x,y in zip(S,Id));inv2=pow(2,-1,q)
 def chi(s):return wd(s,act(B,s,q))*inv2%q
 ck((B[0]+B[3])%q==0 and math.gcd(q,wd((B[0],B[1]),(B[2],B[3])))==1,'actual nondegenerate symplectic tangent chirp')
 for _ in range(261):
  s=(rng.randrange(q),rng.randrange(q));u=(rng.randint(-16,16),rng.choice((-1,0,1)));us=((s[0]-u[0])%q,(s[1]-u[1])%q);Cu=act(B,u,q)
  ck((chi(s)-chi(us)-wd(s,Cu)-inv2*wd(Cu,u))%q==0,'exact torsion chirp Fourier egorov versus closed bare matrix')
  ck(chi(act(T,u,q))==chi(u),'every actual translated orbit has constant quadratic torsion invariant')
  mov=((s[0]-inv2*u[0])%q,(s[1]-inv2*u[1])%q);ck((chi(s)+chi(us)-2*chi(mov)-inv2*chi(u))%q==0,'complete the square for mixed full second harmonic')
 if k==1:
  w={(a,b):cmath.exp(2j*np.pi*chi((a,b))/q) for a,b in itertools.product(range(q),repeat=2)}
  m1=sum(w.values())/q**2;m2=sum(x*x for x in w.values())/q**2;ck(abs(abs(m1)-1/q)<1e-13 and abs(abs(m2)-1/q)<1e-13,'exact physical finite torsion bare Gauss magnitude')
  u=(7,1);mix=sum(x*w[((a-u[0])%q,(b-u[1])%q)] for (a,b),x in w.items())/q**2;ck(abs(mix-m2*cmath.exp(2j*np.pi*(chi(u)*inv2%q)/q))<1e-13,'finite torsion K value keeps the actual complex chirp, not |b|')
  if abs(mix-m1*m1)>.0005:adverse.add('no scalar-free replacement of each translated torsion channel')
  genuine.append([n,q,e,[round(m1.real,8),round(m1.imag,8)],[round(mix.real,8),round(mix.imag,8)]])
# Matrix stress-test for general local Wick recursion: coefficient algebra C=M3, CP unital non-scalar covariance; use direct entry-index noncrossing evaluator on independent fresh increment. In the e=5 input the analogous test is a graded Wick filter instead, next below.
V=1.0;U=np.diag(np.exp(2j*np.pi*np.array([0,1,2])/3));Dlt=lambda a: .6*a+.2*(U@a@U.conj().T)+.2*(U.conj().T@a@U)
ident=np.eye(3,dtype=complex)
def rec_inside(bounds): # covariant X=1 at t=0: two fresh S split the actual word B1 ... Br
 i,j,seq=bounds;left=seq[:i];mid=seq[i:j];right=seq[j:];mm=lambda x: np.linalg.multi_dot(x) if len(x)>=2 else x[0] if x else ident
 return mm(left+[Dlt(mm(mid))]+right)
for r in range(1,7):
 for _ in range(49):
  seq=[np.linalg.qr(np.array([[complex(rng.random(),rng.random()) for _ in range(3)] for j in range(3)]))[0] for i in range(r)]
  for i in range(r):
   for j in range(i+1,r):
    m0=ident
    for v in seq[i:j]:m0=m0@v
    independent=np.zeros((3,3),complex)
    for K,c in ((ident,.6),(U,.2),(U.conj().T,.2)):
     W=ident
     for a1,v in enumerate(seq):
      if a1==i:W=W@K
      if a1==j:W=W@K.conj().T
      W=W@v
     independent+=c*W
    ck(np.max(abs(independent-rec_inside((i,j,seq))))<2e-13,'noncommuting covariance and exact two-insertion response')
    if np.max(abs(independent-np.trace(m0)/3*rec_inside((i,j,seq))))>1e-4:adverse.add('replacing base covariance by scalar trace')
# Finite planar leading diagrams at e=5 for real full repeated path: 1..5 passes allow no cross-traversal pairing, but sixth permits an explicit nested spanning chord.
for r in range(1,9):
 good=[(i,j) for i in range(r) for j in range(i+1,r) if (j-i)%5==0]
 ck((r<=5)==(not good),'order five crossing blockade precisely stops after five passes')
 if r>5:ck((0,5) in good,'sixth pass admits an actual cross-passage contraction')
adverse.add('false zero cross-traversal terms at sixth and higher alternating clock powers')
# Residuated order-domain average on an interval, compare tiling against explicit enumeration without dividing by small domain volume.
for P in (1,5,7,13):
 for h in (23,65,136):
  w=lambda a,b,c: ((a+3*b+5*c)%P)/(P or 1)
  starts=range(h);G=(h//P)*P; rng0=range(G)
  # two absolute coordinate sums; omit categorical order tie blocks, all remaining cells have independent full residues.
  tot=sum(w(a%P,b%P,1) for a in range(h) for b in range(h) if a+1<b)
  cells=sum(w(a%P,b%P,1) for a in range(G) for b in range(G) if a//P+1<b//P)
  mean=sum(w(x,y,1) for x in range(P) for y in range(P))/(P*P)
  count=sum(1 for a in range(G) for b in range(G) if a//P+1<b//P)
  ck(abs(cells-mean*count)<1e-8,'finite residue average exact per separated box')
  ck(0<=tot-cells+1e-9 and tot-cells<=4*(P+1)*h,'residue-cell loss controlled independent of residue count power')
print(json.dumps(dict(total=sum(ckc.values()),sections=ckc,physical_torsion_examples=genuine,negative=sorted(adverse)),sort_keys=True,indent=2))
