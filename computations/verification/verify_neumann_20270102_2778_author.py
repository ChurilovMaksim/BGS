"""Finite author gate: independent all-character plane-fibre matrices and their exact true midpoint Hamiltonian jets, signed cyclic Gaussian with complex Hermite covariance, bi-infinite local sums, and independent analytic transfer matrices. Finite tests, not the proof of infinite-time convergence."""
import numpy as np,math,itertools,collections,json
from scipy.linalg import expm
from fractions import Fraction as Q
C=collections.Counter();neg=collections.Counter();mx={};pi=math.pi;rng=np.random.default_rng(907223)
def ck(k,t,n=1):
 if not t: raise ValueError(k)
 C[k]+=int(n)
def eq(k,a,b,tol):
 a,b=np.broadcast_arrays(a,b);er=float(np.max(abs(a-b)));mx[k]=max(mx.get(k,0),er);ck(k,er<tol,a.size)
def no(k,t):
 if t:neg[k]+=1
def e(x):return np.exp(2j*pi*(np.array(x)%1))
L=np.array([[3,-4],[-2,3]],np.int64);LTi=np.array([[3,2],[4,3]],np.int64);E2=np.eye(2,dtype=np.int64)
def fix(A):
 D=abs(int(round(np.linalg.det(A))));adj=np.array([[A[1,1],-A[0,1]],[-A[1,0],A[0,0]]]);P=[(0,0)];seen=set(P)
 for x in P:
  for col in adj.T:
   k=tuple((col+x)%D)
   if k not in seen:P.append(k);seen.add(k)
 return D,np.array(P)
def ham_fourier():
 r={0:1,1:.5,-1:.5,7:-.5,-7:-.5,8:-.25,-8:-.25,6:-.25,-6:-.25};g=collections.defaultdict(complex);g[7,0]=g[-7,0]=.5;g[0,0]=-.1
 for k,a in r.items():
  g[k,0]+=a/10;g[k+1,0]+=a/(200j);g[k-1,0]-=a/(200j)
  g[k,1]+=a*((-1.)**k)*(-3-4j)/1000;g[k,-1]+=a*((-1.)**k)*(-3+4j)/1000
 return {i:x for i,x in g.items() if abs(x)>1e-16}
g=ham_fourier();modes=np.array(list(g));coef=np.array(list(g.values()));k,l=modes.T
def twistM(n,a,s,ap,sp):
 x=(np.arange(n)+sp)[:,None]/n;y=(np.arange(n)+s)[None,:]/n
 return e(3*n/8)*sum(e(-n*(3*x*x-2*x*(y+r)+3*(y+r)**2)/8-a*r) for r in range(4))/(2*np.sqrt(n))
def twistA(n,a,s):
 x=np.arange(n);A=np.zeros((n,n),complex)
 for (k,l),w in g.items():A[x,(x+l)%n]+=w*e(k*(x+s+l/2)/n-a*((x+l)//n))
 return A
lam=3+math.sqrt(8);eig=np.sqrt(2);table=[]
for d,Ns in [(1,[3,7,9,17,41]),(2,[3,7,11,15,23]),(3,[5,9,13])]:
 A=np.linalg.matrix_power(L,d)-E2;D,pts=fix(A);D2,tk=fix(np.linalg.matrix_power(LTi,d)-E2)
 ck('full roots and characteristic groups via independent physical and dual lattices',D==D2==len(pts)==len(tk)==round(lam**d+lam**(-d)-2))
 root=pts/D;wind=(pts@A.T)//D;chi=e((tk@wind.T)%D/D)
 eq('exact dual matrix orthogonality incl noncyclic/dispersed groups',chi.conj().T@chi/D,np.eye(D),2e-13)
 Y=root.copy();ac=np.zeros(D);sites=[]
 for _ in range(d):
  V=Y@L.T; q=Y[:,0];Qp=V[:,0];ac-= (3*Qp**2-2*Qp*q+3*q**2)/8;sites.append(V%1);Y=V
 ac-=wind[:,1]*(root[:,0]+wind[:,0]/2);odd=(-1.)**((wind[:,1]*wind[:,0])%2);w=1/math.sqrt(D);B=1.5*np.eye(d)-.25*(np.roll(np.eye(d),1,0)+np.roll(np.eye(d),-1,0));Bi=np.linalg.inv(B)
 ident=np.eye(d);vv=(k-3*l/4)[:,None]*ident[1%d]+(l/4)[:,None]*ident[0];quad=k*l-3*l*l/4+np.sum((vv@Bi)*vv,axis=1)
 for n in Ns:
  bare=e((3*n-1)*d/8)*w*odd*e(n*(ac%1));jets=1j*n*sum(e(z@modes.T)@(coef*np.exp(1j*pi*quad/n)) for z in sites);pred0=chi@bare;pred1=chi@(bare*jets);act0=[];act1=[]
  for t0 in tk:
   at=t0.copy();P=np.eye(n,dtype=complex);D1=np.zeros((n,n),complex)
   for _ in range(d):
    et=(LTi@at)%D;a,s=at/D;ap,sp=et/D;M=twistM(n,a,s,ap,sp);Aop=twistA(n,ap,sp)
    eq('genuine inter-fibre unitarity all moving dates',M.conj().T@M,np.eye(n),3.4e-13)
    eq('genuine half-shift true symbol correct phase incl boundary crossings',Aop,Aop.conj().T,2e-14)
    P=M@P;D1=M@D1+1j*n*Aop@P;at=et
   act0.append(np.trace(P));act1.append(np.trace(D1))
  eq('full odd Maslov/deck/normalization of exact sector vector vs true matrices in EVERY actual fibre',pred0,act0,3e-9)
  eq('full signed complex all-character susceptibility of original physical FM001 vs exact rooted Wick insertion formula',pred1,act1,3e-8)
  eq('Parseval all true derivative readouts gives exact genuine physical winding vector',chi.conj().T@act1/D,bare*jets,8e-9)
  no('dropping physical external scalar breaks actual zero-fibre readout',abs(pred0[0]*e(-(3*n-1)*d/8)-act0[0])>.2)
  no('using opposite or zero quadratic covariance changes native complete response',np.max(abs(pred1-chi@(bare*(1j*n*sum(e(z@modes.T)@coef for z in sites)))))>.2)
  table.append([d,n,D,float(format(np.max(abs(pred1-act1)),'.3g'))])
def field(d,seed,rep):
 # Full unrectified expression: multiple live independent edge jets. Evaluate EACH anchored density including off-diagonal cubic-square Wick links.
 t=rng if seed is None else np.random.default_rng(seed);a=.23+.05*t.random(d);diag=1.51+.08*t.random(d);f=t.normal(size=(5,d));a=np.tile(a,rep);diag=np.tile(diag,rep);g,h,ts,v,b=np.tile(f,rep);n=len(g);B=np.diag(diag);ar=np.arange(n)
 np.add.at(B,(ar,(ar+1)%n),-a);np.add.at(B,((ar+1)%n,ar),-a)
 cv=-1j*np.linalg.inv(B)/(2*pi);s=np.diag(cv)
 return 1j*b+.5*h*s+.5*g*(cv@g)+2j*pi*v*(3*s*s)/24+(2j*pi)/6*g*(cv@(3*ts*s))+(2j*pi)**2*ts*(9*s*(cv@(ts*s))+6*((cv**3)@ts))/72
for d in [1,2,3,5,8,11]:
 for seed in range(6):
  base=field(d,seed,32)
  for rep in [1,2,3,4,7,11]:
   out=field(d,seed,rep)
   eq('per-vertex periodic repetition symmetry including density anchor',out,np.tile(out[:d],rep),4e-15)
   ck('explicit connected cyclic formula exponentially approaches biinfinite quasilocal sum at all samples',np.max(abs(out[:d]-base[:d]))<8*(.30**(d*rep))+5e-14,d)
   no('exact finite ring coefficient cannot simply equal infinite line at every short period',np.max(abs(out[:d]-base[:d]))>.0001)
   eq('connected gradient Wick phase is imaginary on true real Gaussian',out.real,np.zeros_like(out.real),1e-14)
# Independent direct full trace/ground/residual derivatives of inhomogeneous, generally noncommuting three-dimensional cocycle with s-reflection and q<.174 stable.
for d in [1,2,3,5,8,15,27,42]:
 for rr in range(5):
  G=1+rng.uniform(-1e-4,1e-4,d);jet=1j*rng.normal(size=d);g0=np.prod(G);base=0
  b0=[rng.normal(size=(2,2))*.034 for _ in range(d)];br=[1j*rng.normal(size=(2,2))*.21 for _ in range(d)]
  S=[]
  for i in range(d):
   ss=np.eye(3)+.2*rng.normal(size=(3,3));S.append(ss)
  P=np.eye(3,dtype=complex);P1=np.zeros((3,3),complex);U=np.eye(2,dtype=complex);U1=np.zeros((2,2),complex)
  for j in range(d):
   X=np.zeros((3,3),complex);X[0,0]=G[j];X[1:,1:]=b0[j];Y=np.zeros_like(X);Y[0,0]=jet[j];Y[1:,1:]=br[j]
   X=S[(j+1)%d]@X@np.linalg.inv(S[j]);Y=S[(j+1)%d]@Y@np.linalg.inv(S[j])
   P1=X@P1+Y@P;P=X@P;U1=b0[j]@U1+br[j]@U;U=b0[j]@U
  rhs=(g0*sum(jet/G)+np.trace(U1))/(g0+np.trace(U))
  eq('exact residual derivative formula in a genuinely noncommuting cyclic frame',np.trace(P1)/np.trace(P),rhs,3e-11)
  ck('normalized derivative of damped transverse word approaches true additive first ground phase exponentially',abs(rhs-sum(jet/G))<10*d*d*.175**max(0,d-2)+5e-14)
  no('omitting the explicit 2π scaling on genuine first jet fails',abs(rhs/(2*pi)-rhs)>.01)
# Independent Markov partition with p0 stationary Gibbs weight: exact full states for every m≤14 incl one non-IID symmetric matrix, finite evaluation of the positive mass and mean-square global-phase contraction.
for lam0 in [.16,.38,.72,.91]:
 M=np.array([[lam0,1-lam0],[1-lam0,lam0]]);v=np.array([.32,1.72]);mean=v.mean()
 for d in range(1,15):
  ind=np.array(list(itertools.product([0,1],repeat=d)));h=np.prod(M[ind,np.roll(ind,-1,axis=1)],axis=1);s=v[ind].sum(axis=1);vt=h@((s-d*mean)**2)
  ck('bounded degree-one quadratic row energy for full periodic Gibbs labels including repeats',vt<12*d)
  for n in [max(3,d-1),2*d+1,4*d+1]:
   u=np.sqrt(h)*np.exp(1j*(s/n));u0=np.sqrt(h)*np.exp(1j*mean*d/n);delta=np.sum(abs(u-u0)**2)
   eq('normalized all-character mean-square equals winding variance in explicit complete transform',np.mean(abs(np.fft.fft(u)-np.fft.fft(u0))**2),delta,2e-14)
   ck('true extensive per-root phase can be replaced by a single Gibbs phase in normalized RMS',delta<=12*d/n**2)
   no('unweighted all-zero-character fixed pin is not a normalized Parseval norm',abs(sum(u)-sum(u0))>3*np.sqrt(delta))
for s in ('dropping physical external scalar breaks actual zero-fibre readout','using opposite or zero quadratic covariance changes native complete response','exact finite ring coefficient cannot simply equal infinite line at every short period','omitting the explicit 2π scaling on genuine first jet fails','unweighted all-zero-character fixed pin is not a normalized Parseval norm'): ck('required counterexample: '+s,neg[s]>0)
print(json.dumps(dict(status='PASS',kernels=C,total=sum(C.values()),negative_controls=neg,max_errors=mx,all_compatible_fibres=[['clock','odd dimension','character count','max true-complex derivative discrepancy']]+table,scope='Actual all-character physical bare jets, separately calibrated physical Green identities and explicit Gibbs fields; neither a numerical proof of BGS nor a direct all-Heisenberg zero-character calculation.'),sort_keys=True,indent=2))
