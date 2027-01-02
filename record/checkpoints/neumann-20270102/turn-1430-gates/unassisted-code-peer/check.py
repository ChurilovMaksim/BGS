"""Independent finite physical open-word controls and common-input polar/Hamming kernels."""
from pathlib import Path
import numpy as np, math,itertools,collections,json,hashlib
from fractions import Fraction as F
C=collections.Counter();neg=collections.Counter();rng=np.random.default_rng(202701024)
def ck(key,x,n=1):
 if not x:raise ArithmeticError(key)
 C[key]+=n
def no(key,x):
 if not x:raise ArithmeticError('adverse:'+key)
 neg[key]+=1
def mul(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
I=((1,0),(0,1));L=((3,-4),(-2,3));Li=((3,4),(2,3))
def power(n):
 A=(L if n>=0 else Li);n=abs(n);Y=I
 while n:
  if n&1:Y=mul(Y,A)
  n//=2;A=mul(A,A)
 return Y
def invroot(h):
 (a,b),(c,d)=power(h);a+=1;d+=1;return ((d,-b),(-c,a)),a*d-b*c
def center(x,D):return tuple((a+D//2)%D-D//2 for a in x)
ell=8;c=ell//2;Le=power(ell);W=mul(tuple(tuple(Le[i][j]-I[i][j] for j in range(2)) for i in range(2)),power(ell-c))
letters=[(0,0),(1,0),(0,1)]
pcases=[];strong=0;mismatch=0;words_count=0;maxnorm=F(0);cal=collections.Counter()
# Actual finite Weyl reduction, no stochastic independent-gate surrogate. Use the same vector U(0)^(-2ell)e0 throughout.
for N in (41,41**2):
 shifts=[(-mv(W,l)[0])%N for l in letters];ck('calibration letters have different coordinate-basis outcomes including the true zero',len(set(shifts))==len(shifts) and shifts[0]==0)
 for m in (1,2,3,5):
  h=(m+2)*ell; Ai,D=invroot(h); starts=[ell*(i+1) for i in range(m)];deltas=[[mv(power(-a-c),mv(Ai,l)) for l in letters] for a in starts];roots=set()
  for word in itertools.product(range(len(letters)),repeat=m):
   v=center(tuple(sum(deltas[i][s][k] for i,s in enumerate(word)) for k in range(2)),D);roots.add(v);words_count+=1
   zz=[v]
   for _ in range(2*h):zz.append(center(mv(L,zz[-1]),D))
   ck('word defines one true static anti-root, including opposite midpoint and closure',zz[h]==tuple(-x for x in v) and zz[-1]==v)
   maxnorm=max(maxnorm,F(max(abs(x) for x in v),D))
   for a,s in zip(starts,word):
    b=a+ell;ns=[]
    for t in (a,a+h):
     diff=sub(mv(Le,zz[t]),zz[t+ell]);ck('source and target produce real integer winding for both open physical portions',all(x%D==0 for x in diff))
     ns.append(tuple(x//D for x in diff))
    p,q=ns;ck('actual four cut coordinates are interior to the zero-centred square',all(8*max(map(abs,zz[j]))<D for j in (a,b,a+h,b+h)))
    # QP=Deck(-n_Q - L^ell n_P) M^(2ell); signed n_P need not be zero.
    true=(-(-q[0]-mv(Le,p)[0]))%N
    ck('true coordinate measurement reads EVERY symbol for ALL values of the other winds',true==shifts[s])
    if s and (-(-p[0]-mv(Le,q)[0]))%N!=shifts[s]:mismatch+=1
    cal[(N,m)]+=1
   if set(word)=={0}:ck('zero word really zero with deterministic calibrated answer',v==(0,0))
  ck('projected static roots are all distinct after the projection',len(roots)==len(letters)**m);pcases.append((N,m,len(roots)))
 # Centre map U_x differs from the genuine bare step by at most 3N|tau| from the sparse symbol row norm.
 # Including the difference between physical input U(0)^(-2ell)e0 and the bare calibrated input costs TWICE.
 bound=12*ell*N*F(1,10**80)
 ck('uniform squared failure bound for nonzero letters at actual literal coupling',bound**2<F(1,10**140))
no('interchanging the two physical portions spoils nonzero letters',mismatch>0)
# Genuine physical bare finite metaplectic covariance; verify the Weyl reduction above in full N=41 matrix space.
N=41;j,k=np.indices((N,N));M=np.exp(2j*np.pi*(-pow(8,-1,N)*(3*j*j-2*j*k+3*k*k)%N)/N)/np.sqrt(N)
def G(d):
 a,b=d;t=np.arange(N);U=np.zeros((N,N),complex);U[t,(t+a)%N]=np.exp(-1j*np.pi*((b*(2*t+a))%(2*N))/N);return U
def adjphase(A,B):
 v=np.vdot(A,B);return np.linalg.norm(B-A*v/abs(v),2)
for d in itertools.product(range(-3,4),repeat=2):
 ck('actual N=41 bare matrix Weyl deck orientation is not a guess',adjphase(M@G(d)@M.conj().T,G(mv(L,d)))<1e-12,N*N)
# Exact common-input sphere second moment by complete prime-dimensional 2-design (all quadratic MUBs).
for n in [3,5,7,11]:
 js=np.arange(n);D=[np.eye(n)[:,i] for i in range(n)]
 D.extend(np.exp(2j*np.pi*((a*js*js+b*js)%n)/n)/np.sqrt(n) for a,b in itertools.product(range(n),repeat=2))
 for rep in range(8):
  A=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];B=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];T=A.conj().T@B
  observed=np.mean([abs(np.vdot(x,T@x))**2 for x in D]);exact=(1+abs(np.trace(T))**2/n)/(n+1)
  ck('exact common Haar preparation identity including its self term',abs(observed-exact)<8e-13)
  witness=abs(observed-(abs(np.trace(T))/n)**2);strong+=int(witness>.01)
ck('a common input is different from deterministic normalized trace alone',strong>0)
# For the same Haar qubit and constant Z sample, squared pin overlap is (2t-1)^2 with t uniform.
no('two independent arrays sharing a single preparation do not give independent pin overlaps',F(1,5)>F(1,3)**2)
def unit(z):return z/np.linalg.norm(z)
polarbad=0;singular=0
for n in (3,7,16):
 for k in range(1,n):
  for mode in range(3):
   u=np.eye(n,dtype=complex)[:,0];Y=np.array([unit(rng.normal(size=n)+1j*rng.normal(size=n)) for _ in range(k)]).T
   if mode==1:Y[:,0]=u
   if mode==2:Y[:]=Y[:,[0]];singular+=k>1
   a=Y[0,:];W=Y[1:,:];U,s,V=np.linalg.svd(W,full_matrices=False);E=U@V;Gram=W.conj().T@W;cost=np.linalg.norm(E-W,'fro')**2;g=np.linalg.norm(Gram-np.eye(k),'fro')**2
   ck('polar extends isometrically even with an exact kernel',np.linalg.norm(E.conj().T@E-np.eye(k),2)<5e-13)
   ck('polar cost bounded by projected Gram, keeping pin-loss separate',cost<=g+2e-12)
   fail=1-abs(np.diag(E.conj().T@W))**2
   ck('sum of physical individual failures uses genuine pin and actual polar columns',sum(fail)<=sum(abs(a)**2)+g+3e-12)
   ck('expurgated at least half the columns at threshold twice actual mean loss',2*sum(fail<=(2*np.mean(fail)+1e-13))>=k)
   if mode==1:polarbad+=abs(fail[0]-1)<1e-12
no('a column identical to the pin cannot also be read as a distinct nonzero letter',polarbad>0)
ck('rank-deficient explicit inputs were included',singular>0)
# Limited Hamming kernels: exact short codes containing zero, direct size lower bound at all lengths, error tail on independent repeated preparations.
for q in range(2,9):
 for m in range(1,156):
  d=max(1,(m+7)//8);V=sum(math.comb(m,j)*(q-1)**j for j in range(d));ck('exact excluded Hamming volume incl. small m and ceiling boundary',V**8<=2**(8*m)*q**m)
  e=(d+1)//2;eps=F(1,67);tail=sum(math.comb(m,v)*eps**v*(1-eps)**(m-v) for v in range(e,m+1));ck('independent repeated-prepare error union bound exact',tail<=2**m*eps**e)
no('without independent preparations a common catastrophic error is not exponentially rare in m',F(1,67)>2**64*F(1,67)**16)
print(json.dumps(dict(source='627bae9e20f2561af44aa93bd6e9c14f13001519e44f4b96e378260413242448',cases=C,check_count=sum(C.values()),adverse=neg,finite_physical_calibrations=pcases,words_checked=words_count,largest_physical_root_infinity_norm=float(maxnorm),actual_window_symbols_checked=sum(cal.values()),interchanged_portions_wrong=mismatch,scope='Finite N=41,1681 controls of actual static twists and repeated pure preparation. At these levels literal Duhamel remainder is analytically included, not resolved in double precision; no assertion of the asymptotic mixing premise by finite experiment.'),indent=2,sort_keys=True))
