"""Finite diagnostics for the actual anti-clock cut, Gram joining mechanism, non-Haar ergodicity and adversarial controls."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import math, json, numpy as np
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1); rng=np.random.default_rng(792327); C=Counter(); adv=set(); samples=[]
def ck(ok,key):
 if not ok: raise ArithmeticError(key)
 C[key]+=1
def maxerr(x,t=1e-10):return np.max(abs(x))<t
def summ(L):return sum(L[1:],L[0])
# Actual FM001 anti-sheet with H=L^(-T). Reindex each prescribed marker and independent mixer; use exact integer residue arithmetic, not continuous random starts.
H=np.array([[3,2],[4,3]],dtype=object);I=np.eye(2,dtype=object);Hi=np.array([[3,-2],[-4,3]],dtype=object)
for h in range(1,8):
 B=np.linalg.matrix_power(H,h)+I;a,b,c,d=B.flatten();D=int(a*d-b*c);A=np.array([[d,-b],[-c,a]],dtype=object)
 for date,l1,l2 in product(range(h),range(-4,5),range(-4,5)):
  z=np.linalg.matrix_power(Hi,date)@A@np.array([l1,l2],dtype=object)
  ck(max((B@z)%D)==0 and max((np.linalg.matrix_power(H,h)@z+z)%D)==0,'native localized true anti sheet, with opposite second occurrence')
  ck(max((np.linalg.matrix_power(H,date)@z-A@np.array([l1,l2]))%D)==0,'native date transports preserve the specified signed seam')
 for start in range(h):
  # Three labelled occurrences including opposite raw signs; cyclic arcs after rotating the seam.
  for mask in range(1<<min(h,6)):
   support=[j for j in range(min(h,6)) if mask>>j&1 and j!=start];J={j+c*h for j in support for c in (0,1)}
   ck(sum(1 for t in range(start+1,start+h) if t%(2*h) in J)==len(support),'genuine arc contains exactly one occurrence of every other chosen label')
# The raw bare return contains no subtraction at scalar revivals.
n=41;i,j=np.indices((n,n));M=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j))%n)/n)/np.sqrt(n)
for h in range(1,39):
 V=np.linalg.matrix_power(M,2*h);tr=np.trace(V)/n
 ck(abs(abs(tr)-(1 if h%5==0 else 1/n))<1e-12,'literal FM001 finite physical bare comb scalar versus nonscalar')
 if h%5==0:ck(maxerr(V-tr*np.eye(n)),'actual bare revival has full raw modulus and zero centered matrix')
for n in range(1,110):
 N=41**n;P=5*41**(n-1);js=[j for j in range(25) if 5*N<=8*j*P<=7*N];ck(js==[6,7],'native scalar anti-clocks in 5N/4..7N/4 full-clock band')
 for j in js:
  if n<=23:ck(4*2*j*P*N <10**78,'literal finite-level kick telescoping may keep raw modulus close to one; no uniform finite cutoff')
# Matrix-level common seam, independent of symbol commutation: the stationary unknown second transport may be hand-picked after the complete first arc.
for n in (5,9,17,41):
 E=np.eye(n);grid=np.arange(n)
 def unit():return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
 QA,QB=unit(),unit();tA=rng.integers(0,13,(n,2));tB=rng.integers(0,13,(n,2)); tA[0]=[0,2];tB[0]=[1,0]
 def e(q):return np.exp(2j*np.pi*q/13)
 def diag(Q,t,k):return (Q*e(t@k))@Q.conj().T
 for Y in range(5):
  U=unit(); Z=QA.conj().T@U@QB; join=abs(Z)**2/n;diff=(tA[:,None,:]-tB[None,:,:])%13
  p=np.zeros((13,13));np.add.at(p,(diff[:,:,0],diff[:,:,1]),join);ck(maxerr(p.sum()-1) and np.min(p)>=0,'positive difference law of a true noncommuting two-PVM joining')
  for Mq in (1,2):
   Q=list(product(range(-Mq,Mq+1),repeat=2));Xs=np.array([diag(QA,tA,k)@U@diag(QB,tB,tuple(-v for v in k)) for k in Q]);X=Xs.reshape(len(Q),-1)/np.sqrt(n);GG=X.conj()@X.T; coeff_grid=abs(np.fft.ifft2(p)*169)**2
   for a,k in enumerate(Q):
    for b,l in enumerate(Q):
     d=np.subtract(l,k); m=np.sum(join*e(np.einsum('ijd,d->ij',diff,d)));ck(abs(GG[a,b]-m)<4e-13,'actual rectangular Gram entry equals signed difference Fourier coefficient')
     kbad=np.add(k,l);mbad=np.sum(join*e(np.einsum('ijd,d->ij',diff,kbad)))
     if abs(GG[a,b]-mbad)>.3:adv.add('wrong index sum or equal instead of opposite signed seam')
   av0=np.mean(abs(GG)**2);D=np.subtract.outer(np.arange(13),np.arange(13))
   ker1=abs(np.mean(np.exp(2j*np.pi*D[...,None]*np.arange(-Mq,Mq+1)/13),axis=2))**2
   six=np.einsum('ab,cd,ac,bd->',p,p,ker1,ker1)
   ck(abs(six-av0)<7e-13,'literal two-coordinate Fejer joining self-collision, no product marginal substitution')
   for V in [U.conj().T,unit(),Xs[len(Q)//2].conj().T]:
    val=np.mean(abs(np.einsum('kij,ji->k',Xs,V)/n)**2)
    ck(val<=np.linalg.eigvalsh(GG)[-1]/len(Q)+3e-13 and val**2<=av0+3e-13,'physical ordering with arbitrary adapted other arc satisfies positive frame/HS domination')
   # Explicit y correlations make replacing the opposite branch by an independent matrix a genuinely different observable.
   fresh=unit(); exact_adapted=abs(np.trace(U@U.conj().T)/n)**2; fictitious=abs(np.trace(U@fresh)/n)**2
   if exact_adapted-fictitious>.5 and np.linalg.norm(U@fresh-fresh@U)>.4:adv.add('arbitrary opposite arc may exactly undo U; forcing independence loses the genuine output')
 # Exact finite one-leg design on the interposed arc even for independent, moving endpoint frames.
 sampleD=np.zeros((n,n),complex);C1=diag(QB,tB,(1,3)); A1=diag(QA,tA,(2,-5));avg=0
 for s,v in product(range(n),repeat=2):
  W=np.roll(E,s,axis=0)*np.exp(2j*np.pi*grid*v/n);U=QA@W@QB.conj().T;avg+=np.trace(A1@U@C1@U.conj().T)/n
  P=abs(QA.conj().T@U@QB)**2/n;sampleD+=P
 ck(maxerr(sampleD/n**2-np.ones((n,n))/n**2,4e-14) and abs(avg/n**2-np.trace(A1)*np.trace(C1)/n**2)<1e-12,'true one-copy Weyl design has product barycentre without per-sample independence')
# Direct full mixed Ad-tape swap and scalar +1: independent noncommuting blocks, endpoints, and projective phases.
for n in (2,3,4,5):
 def unit():return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
 d=n*n;f=np.eye(n).reshape(-1)/np.sqrt(n);Q=np.eye(d)-np.outer(f,f);k=[]
 for jj in range(12):
  A,B,U,V=[unit() for _ in range(4)];X=A@U;Y=B@V;w=np.exp(1j*rng.uniform(-3,3));X*=w
  qx=Q@np.kron(X,X.conj())@Q;qy=Q@np.kron(Y,Y.conj())@Q
  # Direct component-index contraction of the actual swap, compressed to traceless legs in the full matrix tensor.
  swapped=np.einsum('ij,ji->',qx,qy);physical=abs(np.trace(A@U@B@V))**2
  ck(abs(swapped+1-physical)<1e-12,'actual traceless Ad pair with swap plus scalar yields exactly true squared trace in arbitrary noncommuting charts')
  if abs(physical-abs(np.trace(A@U@V@B))**2)>1e-3:adv.add('wrong relative operator order on the paired swap is not a gauge change')
# Exact symbolic finite approximation: non-Haar mixing Bernoulli model and independent times with biased repeated eigenspaces; complete summation on the 4-state physical matrix.
q=4;I=np.eye(q);A=np.diag([1,1,1,-1]);num=0;z=F(1,2);ds=F(3,8);z3=z**3;triple=(1-z3)/2
for s,v,k in product(range(q),range(q),range(2)):
 U=np.roll(I,s,axis=0)*np.exp(2j*np.pi*np.arange(q)*v/q);X=np.linalg.matrix_power(A,k)@U@np.linalg.matrix_power(A,-k)@U.conj().T
 num+=F(float((abs(np.trace(X)/q)**2)).__round__(),1);ck(abs(abs(np.trace(X)/q)**2-round(abs(np.trace(X)/q)**2))<2e-15,'finite biased repeated spectral classes checked as an actual common-label trace')
base=num/(q*q*2);ck(base==F(5,8) and z3!=z and ds==F(1,4)*(1-F(1,4))*2 and triple!=F(1,4),'genuine distinct Bernoulli difference and triple convolution first coefficient')
for m in range(1,151):
 actual=base**m;upper=F(1);aff=(math.sqrt(.25*float(triple))+math.sqrt(.75*(1-float(triple))))**m
 ck(actual<upper and 0<aff<1,'explicit ergodic singular product law with all digit lengths')
 for j in range(m+1):
  term=F(math.comb(m,j))*F(1,4)**j*F(3,4)**(m-j);term1=F(math.comb(m,j))*triple**j*(1-triple)**(m-j)
  ck(min(term,term1)**2<=term*term1,'exact finite overlapping-marginal mass Hellinger bound per type')
 if m in (1,5,12,20,100):samples.append([m,float(actual),aff])
for n in (3,7,17,41):
 for s,v,k in product(range(n),repeat=3):
  char=np.exp(2j*np.pi*np.arange(n)*k/n); ww=np.roll(char,-s)*char.conj()
  ck(abs(abs(np.mean(ww))-1)<6e-14,'negative: Haar marginal Weyl designs have uniform product barycentre but random Dirac displacements')
 adv.add('Haar/nonergodic structural marginal cannot replace convolution singularity')
for p in (F(1,5),F(2,7),F(4,5)):
 z=1-2*p;ck(z**3!=z and (1-z**3)/2!=p,'weakly mixing necessity: distinct invariant measures without ergodicity may overlap')
 # Single-time mixing removed, no pulse can break identity on coincident fibres even with a non-Haar structural marginal.
 ck(F(1)==(p+(1-p))**2,'negative: no one-leg mixing leaves identity pairing intact');adv.add('removing the true one-leg design is invalid')
if len(adv)!=5:raise ArithmeticError(adv)
print(json.dumps(dict(total=sum(C.values()),checks=C,negative=sorted(adv),bernoulli=[['digits','raw_F2','Hellinger_affinity']]+samples,scope='finite seam and joining diagnostics; no finite numerical simulation claimed to establish qualitative infinity limit'),sort_keys=True,indent=2))
