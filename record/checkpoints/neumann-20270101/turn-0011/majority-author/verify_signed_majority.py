"""Finite author checks, honest about finite algebra vs analytic W6 estimates."""
import collections,itertools,math,random,json,sys
from fractions import Fraction as F
import numpy as np
import mpmath as mp
mut=sys.argv[1] if len(sys.argv)>1 else ''
C=collections.Counter()
def ck(key,x):
 if not x:raise ArithmeticError(key)
 C[key]+=1
def near(x,y,tol=2e-10):return np.max(np.abs(x-y))<tol
def kr(*args):
 z=np.array([[1]])
 for y in args:z=np.kron(z,y)
 return z
# Exact scalar hardening on complete attainable supports and chronological affinity products.
for m in range(2,34):
 for a in range(1,8):
  P=1-F(1,2**m*a)
  for H in range(1,8):
   f=sum((-1)**(j+1)*math.comb(H,j)*P**j for j in range(1,H+1))
   ck('entire prescribed hard flag can use arbitrary fixed Richardson order',1-f==(1-P)**(1 if mut=='richardson' else H))
for n in (3,5):
 rng=np.random.default_rng(9003+n);idx=np.arange(n)
 A=np.zeros((n,n),complex)
 for x,y in itertools.product(range(n),repeat=2):A[x,y]=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/np.sqrt(n)
 ck('ordinary true odd bare midpoint cat is unitary',near(A@A.conj().T,np.eye(n)))
 ph=np.array([.15+.7*((j+1)/(n+1)) for j in range(n)])
 chi=(np.diag(np.cos(ph)),np.diag(np.sin(ph)))
 ck('finite real moving symbol system is an exact square partition',near(sum(x.conj().T@x for x in chi),np.eye(n)))
 for dur in (2,3):
  seq=[[np.diag(np.exp(1j*rng.uniform(-2,2,n))) for _ in range(dur)] for _ in range(3)]
  S=np.eye(n**3,dtype=complex);MIX=[np.eye(n*n,dtype=complex)]*3
  for t in range(dur):
   W=sum(kr(chi[i]@chi[j]@seq[0][t]@A,(chi[i]@seq[1][t]@A).conj(),(chi[j]@seq[2][t]@A).conj()) for i,j in itertools.product(range(2),repeat=2))
   S=W@S
  F1=[];F2=[];FF=[];VV=[];singleterms=[];cross=np.zeros_like(S)
  for sl in itertools.product(range(2),repeat=dur):
   K1=K2=np.eye(n,dtype=complex)
   for t,a in enumerate(sl):
    K1=chi[a]@seq[1][t]@A@K1;K2=chi[a]@seq[2][t]@A@K2
   F1.append(K1);F2.append(K2)
  for ia,sla in enumerate(itertools.product(range(2),repeat=dur)):
   for ib,slb in enumerate(itertools.product(range(2),repeat=dur)):
    X=np.eye(n,dtype=complex)
    for t,(a,b) in enumerate(zip(sla,slb)):
     X=chi[a]@chi[b]@seq[0][t]@((seq[0][t] if mut=='duplicate_phase' else np.eye(n))@A)@X
    Y=F1[ia];Z=F2[ib]
    cross+=kr(X,Y.conj(),Z.conj());FF.append(X.ravel());VV.append(kr(Y,Z).ravel());singleterms.append((X,Y,Z))
  ck('independent phase at each vertex once, exact chronological full edge-word sum',near(S,cross))
  FX=np.array(FF).T;FY=np.array(VV).T
  cu=FX@FY.conj().T
  ck('central cross Gram rank at most dimension of ONE copy squared',np.linalg.matrix_rank(cu,tol=1e-10)<=n**2)
  ck('reshuffling preserves full Hilbert-Schmidt norm not operator spectrum',abs(np.linalg.norm(S)-np.linalg.norm(cu))<5e-10)
  op=lambda x:np.linalg.svd(x,compute_uv=False)[0]
  us=op(np.array([x.ravel() for x in F1]).T)*op(np.array([x.ravel() for x in F2]).T)
  ck('two negative-shore word frames factor despite differing input digit lists',abs(op(FY)-us)<5e-10)
  ck('genuine 1:2 imbalance dimension bound numerically upper bounds complete block',op(S)<=n*op(FX)*us+5e-10)
  GP=[np.diag(np.exp(1j*rng.normal(size=n)))@A for _ in range(3)];sW=np.zeros((n*n,n*n))
  for i,j in itertools.product(range(n),repeat=2):sW[j*n+i,i*n+j]=1
  tr1=np.trace(kr(*[GP[0],GP[1].conj(),GP[2].conj()])@S@kr(np.eye(n),sW))
  tr2=sum(np.trace(GP[0]@X)*(np.trace(GP[1]@Y)*np.trace(GP[2]@Z) if mut=='unsown' else np.trace(GP[1]@Y@GP[2]@Z)).conjugate() for X,Y,Z in singleterms)
  ck('same orbit negative grade sewn by swap not two independent traces',abs(tr1-tr2)<2e-9)
  E=np.eye(n).reshape(n*n);D=np.outer(E,E)/n;products=[]
  for t in range(dur):
   K=[c@seq[0][t]@A for c in chi];channels=sum(kr(v,v.conj()) for v in K)
   ck('each independent digit coherent-polar comparator is exactly bistochastic',near(channels@D,D) and near(D@channels,D))
   products.append(channels)
  true=small=np.eye(n*n,dtype=complex)
  for t,T in enumerate(products):
   true=T@true;small=((products[0] if mut=='autonomous' else T)-D)@small
  ck('nonautonomous complete block depolarization errors compose EXACTLY',near(true-D,small))
# Direct literal physical kick on native N=41 at 110 decimal digits, without mistaking rounded identity for verification.
mp.mp.dps=116;jI=mp.j;tw=2*mp.pi
R=lambda q:(1-mp.cos(7*tw*q))*(1+mp.cos(tw*q))
def entries(n,x):
 q=mp.mpf(x)/n;alpha=mp.mpc(-3,4)/5
 return ((x,mp.cos(7*tw*q)+R(q)/10+R(q)*mp.sin(tw*q)/100-mp.mpf(1)/10),
   ((x+1)%n,mp.conj(alpha)*R((mp.mpf(x)+mp.mpf('.5'))/n+mp.mpf('.5'))/200),
   ((x-1)%n,alpha*R((mp.mpf(x)-mp.mpf('.5'))/n+mp.mpf('.5'))/200))
def meta(n,x,y):return mp.exp(jI*tw*((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/mp.sqrt(n)
for n in (5,7,41):
 H=mp.matrix(n);M=mp.matrix(n)
 for x in range(n):
  for j,v in entries(n,x):H[x,j]+=v
  for j in range(n):M[x,j]=meta(n,x,j)
 ck('literal ordinary-midpoint physical generator equals its conjugate transpose',mp.mnorm(H-H.H,'inf')<mp.mpf('1e-105'))
 t=mp.mpf('1e-80')*n
 # True exponential remainder ≤ exp(t||A||) (t||A||)^2/2; below actual precision of test.
 norm=mp.mnorm(H,'inf');dom=mp.exp(t*norm)*(t*norm)**2/2
 ck('true native kick second-order Taylor enclosure beats 110-digit test precision',dom<mp.mpf('1e-150'))
 U=M+jI*t*H*M
 ck('literal nonzero native perturbation is resolved rather than rounded to bare',mp.mnorm(U-M,'inf')>t/100 and mp.mnorm(U*U.H-mp.eye(n),'inf')<mp.mpf('1e-108'))
 u=[mp.mpf(i+1)/(n+1) for i in range(n)]
 for a in (0,1,2,3):
  W=mp.diag([mp.exp(jI*x*(a+1)) for x in u])
  A=mp.diag([mp.cos(x+a/11) for x in u]);B=mp.diag([mp.sin(x+a/11) for x in u]);T=A*W*U;V=B*W*U
  ck('at true first native dimension tested row/column losslessness before asymptotics',mp.mnorm(T.H*T+V.H*V-mp.eye(n),'inf')<mp.mpf('1e-107') and mp.mnorm(T*T.H+V*V.H-mp.eye(n),'inf')<mp.mpf('1e-107'))
# Exact sparse-degree truncation and endpoints (no probabilistic interpretation).
RND=random.Random(8164)
for m in range(2,11):
 for K in range(1,min(5,m+1)):
  H=[0]+[RND.randrange(-50,51) for _ in range((1<<m)-1)]
  coeff={}
  for s in range(1<<m):
   if s.bit_count()>K:continue
   u=s;A=0
   while True:
    A+=(-1)**(s.bit_count()-u.bit_count())*H[u]
    if u==0:break
    u=(u-1)&s
   coeff[s]=A
  for mask in range(1<<m):
   low=sum(v for t,v in coeff.items() if not (t&~mask))
   if mask.bit_count()<=K:
    ck('truncation is EXACT up to and including threshold degree',low==H[mask])
   else:
    ck('nonlinear remainder remains polynomially charged without assuming signs',abs(H[mask]-low)<=51*(1+sum(math.comb(m,j)*2**j for j in range(K+1))))
   if mask.bit_count()==K and K>=1:
    clipped=low-(coeff[mask] if mut=='degree' else 0)
    ck('no silent loss of top retained degree',clipped==H[mask])
# One coordinate alone is insufficient; high multiplicity points share both lag and start bins.
for m in (50,64,100,121):
 for B in (2,3,4):
  if B*B+1>=m:continue
  for _ in range(60):
   lag=RND.sample(range(m),B*B+1);st=[RND.randrange(m) for a in lag];groups=collections.defaultdict(list)
   for a,t in zip(lag,st):groups[a*B//m,t*B//m].append((a,t))
   witness=next(l[:2] for l in groups.values() if len(l)>=2);(a,s),(b,t)=witness
   ck('more than B² distinct successes force simultaneous lag AND start closeness',0<abs(a-b)<=math.ceil(m/B) and abs(s-t)<=math.ceil(m/B))
   l=3*m//5;A={(i+s)%m for i in range(l)};L={(i+t)%m for i in range(l)}
   w=[i%m in A&L for i in range(2*m)];best=0;z=0
   for v in w:z=z+1 if v else 0;best=max(best,z)
   ck('same-bin starts have one long common consecutive interval even across the seam',best>=l-abs(t-s))
 if mut=='only_lags':
  a=0;b=1;s=0;t=m//2;l=3*m//5
  ck('nearby offsets alone cannot force an almost-full interval at distant starts',l-abs(a-b)<=2*l-m+1)
# Fixed disclosed constants, all choices genuinely compatible.
h0=mp.log(3+2*mp.sqrt(2));eps=mp.mpf('3e-8');delta=mp.mpf('1e-7')
for rr in (mp.mpf('.5'),mp.mpf('.500000000000001'),mp.mpf('.51'),mp.mpf('.9'),mp.mpf('1')):
 pos=eps/2+delta*6+mp.mpf('1e-6')
 ck('true macroscopic column rate beats calibrated possible-target pressure uniformly',pos<(mp.mpf('1e-9') if mut=='margin' else mp.mpf('1e-4'))*rr)
 ck('bounded-digit local supporting word retains explicit safe exponential margin',mp.mpf('.01')<mp.mpf('.4')/13 and mp.mpf('.01')/20>mp.mpf('.0001'))
for n in (10**2,10**6,10**20,10**100,10**1000):
 n=mp.mpf(n)
 ck('local guiding leading contraction after 3 log N is at least N^-2',mp.sqrt(n)*mp.power(mp.mpf('5.5'),-3*mp.log(n)/2)<n**(-2))
print(json.dumps(C,sort_keys=True));print('PASS: nonautonomous 1X/2Y Choi/reshuffle/sewing, checked literal fixed kick at 116 digits incl N=41, Richardson error, all-offset nonlinear truncation, joint-start bins and explicit true-rate arithmetic; not a formal WKB asymptotic proof.')
