"""Finite exact restricted phase geometry, alias/coarse Fourier tests, and empirical atom-aware adaptive projector windows."""
from collections import Counter
import math,cmath,random,itertools,json,numpy as np
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1);r=random.Random(384169);C=Counter();adv=set();samples=[]
def ck(c,m):
 if not c:raise ArithmeticError(m)
 C[m]+=1
H=np.array([[3,4],[2,3]],np.int64);Id=np.eye(2,dtype=np.int64)
def mult(A,B,n):return tuple((A[i//2*2]*B[i%2]+A[i//2*2+1]*B[2+i%2])%n for i in range(4))
unit=(1,0,0,1);mat=(3,4,2,3)
def pp(a,k,n):
 c=unit
 while k:
  if k%2:c=mult(c,a,n)
  a=mult(a,a,n);k//=2
 return c
def val(t):
 v=0
 while t%41==0:v+=1;t//=41
 return v
for h in (1,2,3,4,5,6,7,8):
 B=np.linalg.matrix_power(H,h)+Id;s=h//2
 if not h%2:
  g=int(np.trace(np.linalg.matrix_power(H,s)));base=[(0,0)];n0=1;numMap=np.linalg.matrix_power(H,s)
 else:
  g0,g=1,5
  if s==0:g=1
  else:
   for _ in range(1,s):g0,g=g,6*g-g0
  W=H+Id;base=[(x,y) for x in range(8) for y in range(8) if max(abs((W@np.array([x,y]))%8))==0];n0=8;numMap=np.linalg.matrix_power(H,s)@W
 ck(np.array_equal(B,g*numMap),'actual both-parity anti-grid factor')
 t=np.indices((g,g)).reshape(2,-1);size=g*g*len(base)
 for N in (3,41):
  key=[(n0*t+np.array(b,dtype=np.int64)[:,None],numMap@t+(numMap@np.array(b,dtype=np.int64)//n0)[:,None]) for b in base];n=n0*g
  for x0,x1,y0,y1 in ((0,1,0,1),(.083,.549,.125,.815),(.3,.31,.4,.43)):
   count=np.zeros(N*N,dtype=np.int64)
   for loc,x in key:
    cond=(loc[0]>=x0*n)&(loc[0]<x1*n)&(loc[1]>=y0*n)&(loc[1]<y1*n)
    count+=np.bincount((x[0,cond]%N)*N+x[1,cond]%N,minlength=N*N)
   expect=size*(x1-x0)*(y1-y0)/(N*N)
   for cnt in count:ck(abs(cnt-expect)<=len(base)*(2.1*g/N+2.1),'every original twist rectangle×integer pre-residue floor count')
  if N==41:
   Np=(41**4);realS=pp(mat,h,Np);Iplus=tuple((a+b)%Np for a,b in zip(realS,unit));det=(Iplus[0]*Iplus[3]-Iplus[1]*Iplus[2])%Np
   ck(math.gcd(det,Np)==1,'genuine anti C+ is a 41-unit')
   inv=tuple(v*pow(det,-1,Np)%Np for v in (Iplus[3],-Iplus[1],-Iplus[2],Iplus[0]))
   for j in [1,2,3,5,7,13,41,5*41,5*41**3,41**7+1, 41**8*5+5]:
    A=tuple((x-y)%Np for x,y in zip(pp(mat,2*h*j,Np),unit));Lj=mult(A,inv,Np);d=1 if (h*j)%5 else 41**min(4,1+val(h*j))
    ck(math.gcd(Np,*Lj)==d and (d==Np or math.gcd((Lj[0]*Lj[3]-Lj[1]*Lj[2])//d**2,41)==1),'actual huge power restricted residue image d_j in both axes')
# Conditional Parseval on actual Weyl labels: freely chosen complex coefficient fixture incl nonsymmetric residual permutation; compare every residue and every frequency when small.
for N in (25,41,45,49):
 I,J=np.indices((N,N));qv=[q for q in range(1,N+1) if N%q==0];u=(3*I+2*J)%N;v=(4*I+3*J)%N
 k=np.array([complex(r.uniform(-1,1),r.uniform(-1,1)) for _ in range(N*N)]).reshape(N,N);k/=np.linalg.norm(k)
 phase=np.exp(2j*np.pi*((3*I*I+J*I-2*J)%N)/N);l=k*np.conj(k[u,v])*phase
 for q in qv:
  bins=np.zeros((q,q));ls=np.zeros((q,q),complex);np.add.at(bins,(I%q,J%q),abs(k)**2);np.add.at(ls,(I%q,J%q),l)
  c=np.fft.fft2(l)[::N//q,::N//q]
  ck(abs(np.mean(abs(c)**2)-np.sum(abs(ls)**2))<1e-12,'actual restricted subgroup Parseval retains all aliases')
  m=np.indices((q,q));i=(3*m[0]+2*m[1])%q;j=(4*m[0]+3*m[1])%q
  for a,b in itertools.product(range(q),repeat=2):ck(abs(ls[a,b])**2<=bins[a,b]*bins[i[a,b],j[a,b]]+2e-15,'pointwise correct coarse-bin Cauchy incl permutation')
  ck(np.mean(abs(c)**2)<=np.max(bins)+2e-15,'maximum-bin conditional self-correlation bound')
  if q<N and abs(np.mean(abs(c)**2)-np.sum(abs(l)**2))>1e-7:adv.add('wrong full-group Parseval on restricted mesh')
# Genuine composite 41² Weyl spectrum and translated normalized trace on a finite diagonal chirp: individual coefficients 1/sqrt(41), all mass nevertheless in one 41-bin.
N=41**2;q=41;j=np.arange(N);f=np.exp(2j*np.pi*(j*j%q)/q);coef=np.fft.fft(f)/N
bins=np.zeros(q);np.add.at(bins,j%q,abs(coef)**2)
ck(abs(np.max(abs(coef))-1/math.sqrt(q))<1e-14 and abs(bins[0]-1)<2e-14,'fine-spread but fully aliased physical Weyl test unitary')
for k in range(q):
 true=(np.vdot(f,np.roll(f,-k*(N//q)))/N);ck(abs(true-np.fft.ifft(bins)[k]*q)<1e-13,'true K* Weyl K Weyl* identifies normalized coarse Fourier coefficient')
adv.add('fine max Weyl coefficient alone cannot eliminate coarse residue mass')
# Exact N=41 fixed depth Weyl basis, centered scalar vs uncentered trace and power at literal arithmetic revivals.
n=41;xx,yy=np.indices((n,n));M=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*xx*xx-2*xx*yy+3*yy*yy))%n)/n)/np.sqrt(n)
for h in range(1,8):
 for j in (1,2,5,9,25):
  B=np.linalg.matrix_power(M,2*h*j);t=np.trace(B)/n
  ck(abs(abs(t)-(1 if not (h*j)%5 else 1/n))<4e-12,'full tori physical bare moment modulus including order-five hidden revival')
  if not h*j%5:
   ck(np.linalg.norm(B-t*np.eye(n))<1e-10,'centered native scalar power vanishes without information on F')
   if abs(t)>.99:adv.add('omitting scalar centering overstates stationary disappearance')
# Orbit quantiles from empirical masses and strong atoms, checked on every atom-endpoint interval (including singletons), and original matrix definition of sequential weights.
def blocks(m,delta):
 H=[];acc=[];sum0=0
 for i,t in enumerate(m):
  if t>delta:
   if acc:H.append(acc)
   H.append([i]);acc=[];sum0=0
  else:
   acc.append(i);sum0+=t
   if sum0>=delta:H.append(acc);acc=[];sum0=0
 if acc:H.append(acc)
 return H
for n in (9,17,31,43):
 for seed in range(9):
  s=np.array([r.choices(list(range(11)),weights=[9,1,2,1,1,3,1,1,1,1,1])[0] for i in range(n)]);t=np.array([r.choices(list(range(13)),weights=[1,1,7,1,2,1,1,1,1,1,1,1,4])[0] for i in range(n)])
  rng=np.random.default_rng(n*100+seed);U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];W=abs(U)**2/n
  ck(np.max(abs(W.sum(0)-1/n))<2e-15 and np.max(abs(W.sum(1)-1/n))<2e-15,'actual two-basis overlap has both correct positive marginals')
  vals,cts=np.unique(t,return_counts=True);m=cts/n
  for delta in (.06,.12,.19,.3):
   bb=blocks(m,delta)
   ck(len(bb)<=int(3/delta)+1,'orbit quantile bins bounded even at heavy repeated eigenvalues')
   for lo in range(len(m)):
    for hi in range(lo,len(m)):
     req=set(range(lo,hi+1));small=set(i for b in bb if set(b)<=req for i in b);diff=sorted(req-small)
     ck(sum(m[i] for i in diff)<=4*delta+1e-14 and all(i not in diff for i in req if m[i]>delta),'all hard arc endpoints including heavy singletons bracketed')
     z=np.array([v in vals[list(req)] for v in t]);zz=np.array([v in vals[sorted(small)] for v in t]);y=(s>=1)&(s<=4)
     joint=np.sum(W[np.ix_(y,z)]);app=np.sum(W[np.ix_(y,zz)]);ck(0<=joint-app+1e-14 and joint-app<=sum(m[i] for i in diff)+1e-14,'empirical chosen spectral overlap error bounded by changed marginal')
     if not diff and lo==hi and m[lo]>delta:adv.add('smoothing a heavy atom as if it were diffuse Haar')
# One small true metaplectic ordinary set of actual torsion residues at fixed power; include both eigenbasis choices via conjugation.
print(json.dumps(dict(total=sum(C.values()),cases=C,negative=sorted(adv),scope='finite residue/positive-product/quantile checks; not infinite Heisenberg proof'),indent=2,sort_keys=True))
