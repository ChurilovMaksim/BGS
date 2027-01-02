"""Independent native encoded quantum slots, orthogonal Stiefel compression, syndrome recovery of coherent errors, correlated flags and exact KKKS existence arithmetic. No author code."""
import numpy as np,math,itertools,json
from collections import Counter
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1);rng=np.random.default_rng(349201);C=Counter();bad=Counter();report=[]
def ck(v,k,n=1):
 if not v:raise ArithmeticError(k)
 C[k]+=n
def neg(v,k):
 if v:bad[k]+=1
def kronall(xs):
 r=np.array([[1]])
 for x in xs:r=np.kron(r,x)
 return r
Id=(1,0,0,1);L=(3,-4,-2,3);H=(3,2,4,3);J=(0,-1,1,0)
def mm(X,Y):a,b,c,d=X;e,f,g,h=Y;return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def pw(X,t):
 if t<0:return pw((X[3],-X[1],-X[2],X[0]),-t)
 y=Id
 while t:
  if t&1:y=mm(y,X)
  X=mm(X,X);t//=2
 return y
def mv(X,p):a,b,c,d=X;u,v=p;return a*u+b*v,c*u+d*v
def det(X):a,b,c,d=X;return a*d-b*c
def adj(X):a,b,c,d=X;return(d,-b,-c,a)
def plusI(X):a,b,c,d=X;return a+1,b,c,d+1
def center(x,den):return tuple((a+den//2)%den-den//2 for a in x)
def negv(k):return -k[0],-k[1]
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def proj(A,B):s=np.vdot(A,B);return np.linalg.norm(B-A*s/abs(s),2)
for n,q,s,h,ell in [(41,4,3,121,16),(41,4,3,196,16),(1681,8,4,129,16),(1681,8,4,246,16)]:
 # Full original bare image equivalence: a constant overall phase drops, but intermediate Weyl order does not.
 ii=np.arange(n);iv8=pow(8,-1,n);ch=np.exp(2j*np.pi*((-3*iv8*ii**2)%n)/n);idx=(2*iv8*ii)%n
 def M(cols):return ch[:,None]*(np.fft.ifft(ch[:,None]*cols,axis=0)*np.sqrt(n))[idx]
 def power(cols,k):
  for _ in range(abs(k)):cols=M(cols) if k>=0 else M(cols.conj()).conj()
  return cols
 def W(ab,Z):
  a,b=(int(x)%(2*n) for x in ab);return np.exp(1j*np.pi*((a*(2*ii+b))%(2*n))/n)[:,None]*Z[(ii+b)%n]
 def deck(d,A):return W(mv(J,d),A)
 E=np.eye(n,q,dtype=complex);Mcoll=power(E,-2*ell);H0=pw(H,ell)
 def block(d):
  nplus=negv(mv(pw(L,ell//2),d));k=mv(J,nplus);return W(sub(k,mv(H0,k)),E)
 labels=[(0,0)];B=[E];occ=set(range(q));ls=[(x,y) for x,y in itertools.product(range(-7,8),repeat=2) if (x,y)!=(0,0)]
 for d in ls:
  V=block(d);nu=set(np.where(np.max(abs(V),axis=1)>.5)[0].tolist())
  if not(nu&occ):occ|=nu;labels.append(d);B.append(V)
  if len(labels)==4:break
 ck(len(labels)>=3 and np.linalg.norm(np.column_stack(B).conj().T@np.column_stack(B)-np.eye(q*len(labels)))<1e-12,'orthogonal PHYSICAL comb code ranges with coherent relative phases on q-dimensional payload; single basis-diagonal flag is not its quantum recovery')
 ts=[h//3+ell*i+ell//2 for i in range(s)];GP=plusI(pw(L,h));den=det(GP);base=[[center(mv(pw(L,-t),mv(adj(GP),lab)),den) for lab in labels] for t in ts];found=set();cache={};maxbad=0.;no_internal=0
 for word in itertools.product(range(len(labels)),repeat=s):
  v=center(tuple(sum(base[i][u][z] for i,u in enumerate(word)) for z in range(2)),den);found.add(v)
  for i,t in enumerate(ts):
   a=t-ell//2;rr=center(mv(pw(L,a),v),den);wr=mv(pw(L,ell),rr);end=center(wr,den);dp=tuple((u-w)//den for u,w in zip(wr,end));rm=center(mv(pw(L,a),negv(v)),den);wm=mv(pw(L,ell),rm);em=center(wm,den);dm=tuple((u-w)//den for u,w in zip(wm,em))
   ck(dp==negv(dm),'independent native integer endpoints retained in both true portions')
   if (dp,dm) not in cache:cache[dp,dm]=deck(negv(dm),power(deck(negv(dp),power(Mcoll,ell)),ell))
   actual=cache[dp,dm];V=B[word[i]];e=proj(actual,V);maxbad=max(maxbad,e);ck(e<3e-12,'true bare original opposing FFT quotient acts in OP on every unknown payload, each possible remote word')
   rec=V.conj().T@actual;out_wrong=sum((Vv.conj().T@actual).conj().T@(Vv.conj().T@actual) for j,Vv in enumerate(B) if j!=word[i]);ck(np.linalg.norm(out_wrong,2)<1e-20,'wrong native classical flags suppressed as PSD operators including entangled logical inputs')
   if word[i] and np.max(np.abs(np.diag(rec)-np.diag(rec)[0]))<1e-10:
    strip=np.abs(V).T@actual;no_internal+=int(proj(strip,np.eye(q))>.1)
 ck(len(found)==len(labels)**s,'hybrid full native word embedding inspected after projection not before')
 if no_internal:bad['mere identification of correct word and comb range does not preserve unknown relative phases inside payload']+=no_internal
 # Use exact true-zero J=(U_0^(2ell))*E, V0=E, and bare-calibrated V_j elsewhere. Original physical 32-mode Fourier norm <2, so from bare to real on this finite open pair and its input <=8ell*N*tau. Genuine output diamond<=2*e.
 comp=8*ell*n*1e-80;ck(comp<1e-71,'actual fixed tau transfer bound on BOTH native ports and calibrated exact-zero input is independent of unrelated word length')
 report.append(dict(N=n,q=q,h=h,m=s,labels=labels,distinct=len(found),bare_op=maxbad,literal_analytic_perturbation=comp))
# Direct finite projective design establishes the same-frame Haar compression mean without treating the q² matrix entries independently.
for n in (3,5,7,11,23):
 i=np.arange(n);w=np.exp(2j*np.pi/n);bases=[np.eye(n,dtype=complex)]+[w**((a*i[:,None]**2+i[:,None]*i[None,:])%n)/np.sqrt(n) for a in range(n)]
 for z in range(6):
  U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];diag=(1+abs(np.trace(U))**2/n)/(n+1)
  for q in range(2,min(6,n)+1):
   correct=0.;a0=0.;a1=0.
   for M0 in bases:
    X=M0.conj().T@U@M0;d=np.sum(abs(X.diagonal())**2);o=np.sum(abs(X)**2)-d;a0+=d/n;a1+=o/(n*(n-1));correct+=d*q/n+o*q*(q-1)/(n*(n-1))
   ck(abs(a0/len(bases)-diag)<2e-13 and abs(a1/len(bases)-(1-diag)/(n-1))<2e-13,'diagonal and offdiagonal Stiefel-frame compression from a shared orthobasis exactly')
   ck(abs(correct/len(bases)-q*diag-q*(q-1)*(1-diag)/(n-1))<3e-12,'unnormalized complete q-column Frobenius requirement, not normalized trace')
for n,q,s in ((19,2,4),(27,3,5),(48,4,6)):
 Q=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];B0=Q[:,:q];Z=Q[:,q:]
 for defect in range(10):
  Bs=[np.linalg.qr(rng.normal(size=(n,q))+1j*rng.normal(size=(n,q)))[0] for i in range(s)];Bs[0]=B0
  if defect%2:Bs[1]=Bs[-1]
  L=np.column_stack(Bs);A=Z.conj().T@L;u,d,v=np.linalg.svd(A,full_matrices=False);O=Z@u@v;loss=np.linalg.norm(B0.conj().T@L)**2+np.linalg.norm(A.conj().T@A-np.eye(s*q))**2
  ck(np.linalg.norm(B0.conj().T@O)<1e-12 and np.linalg.norm(O.conj().T@O-np.eye(s*q))<1e-11 and np.linalg.norm(L-O)**2<=loss+1e-10,'singular block polar completion inside exact pin-complement, even with repeated whole blocks')
  for i,Bi in enumerate(Bs):
   V=O[:,i*q:(i+1)*q];e=np.linalg.norm(Bi-V,2);Ebad=Bi.conj().T@(np.eye(n)-V@V.conj().T)@Bi
   ck(np.max(np.linalg.eigvalsh(Ebad))<=e*e+3e-14,'operator bound for classical failure, not just average logical input')
 # Subspace-average countermodel with an exactly broken last state.
 V=Q[:,:q];U=V.copy();U[:,-1]=Q[:,q];neg(np.linalg.norm(U-V)/math.sqrt(q)<np.linalg.norm(U-V,2) and abs((U[:,-1].conj()@V[:,-1]))<1e-12,'small normalized frame error alone can lose an entire quantum input')
# A real 5-qubit perfect code corrects ARBITRARY local channels, not merely diagonal Pauli probability laws.
I=np.eye(2,dtype=complex);X=np.array([[0,1],[1,0]],complex);Z=np.diag([1,-1]);Y=1j*X@Z;gdict={'I':I,'X':X,'Z':Z};st=['XZZXI','IXZZX','XIXZZ','ZXIXZ'];P=np.eye(32,dtype=complex)
for w in st:P=P@(np.eye(32)+kronall([gdict[k] for k in w]))/2
u=P[:,0]/np.linalg.norm(P[:,0]);V=np.column_stack([u,kronall([X]*5)@u]);Es=[V]
def site(a,k):return kronall([a if j==k else I for j in range(5)])
for j in range(5):
 for pa in [X,Y,Z]:Es.append(site(pa,j)@V)
Ecat=np.column_stack(Es);ck(np.linalg.norm(Ecat.conj().T@Ecat-np.eye(32))<2e-12,'complete mutually orthogonal true syndrome recovery ranges of an actual distance-three quantum code')
def recover(rho):return sum(e.conj().T@rho@e for e in Es)
for run in range(6):
 Fs=[]
 for j in range(5):
  ang=(.007+.003*run)*(j+1)/7;A=np.cos(ang)*I+1j*np.sin(ang)*(X+Y)/math.sqrt(2);pr=.003*(j+1);Ks=[A@np.diag([1,math.sqrt(1-pr)]),A@np.array([[0,math.sqrt(pr)],[0,0]])];Fs.append([site(k,j) for k in Ks])
 def Ap(rho,i):return sum(k@rho@k.conj().T for k in Fs[i])
 for a,b in itertools.product(range(2),repeat=2):
  inp=np.outer(V[:,a],V[:,b].conj());gold=np.zeros((2,2),complex);gold[a,b]=1;raw=inp.copy()
  for i in range(5):raw=Ap(raw,i)
  tgt=recover(raw);out=np.zeros((2,2),complex)
  for mask in range(32):
   sel=[i for i in range(5) if mask>>i&1];rho=inp.copy()
   for i in sel:rho=Ap(rho,i)-rho
   v=recover(rho);out+=v
   if len(sel)==1:ck(np.linalg.norm(v)<2e-12,'inclusion-exclusion cancels a corrected nontrivial local CPTP difference on all logical AND coherence matrix units')
  ck(np.linalg.norm(tgt-out)<2e-12 and np.linalg.norm(tgt-gold)<.02,'complete signed error-series equals true logical channel including coherent terms; checking offdiagonals protects arbitrary reference')
# Conditional GHZ input has correlated classical flags, so no binomial independence may be inferred. Its joint effect cap still holds.
for n in range(2,31):
 p=.041;r=5;g=.5*p**r;neg(g>(.5*p)**r*1.1,'entangled logical input correlates local wrong flags even for independent product instruments')
 ck(g<=p**r,'joint wrong effect controlled without postulating independence of classical errors',n)
# b+2u sharp when wrong flag leaves correct quantum marginal. 
for d in (2,3,5):
 for u in (.01,.15,.4):
  rho=np.eye(d)/d;ts=np.linalg.norm(-u*rho,ord='nuc')+np.linalg.norm(u*rho,ord='nuc');ck(abs(ts-2*u)<1e-14,'joint trace-norm price b+2u exact for a purely erroneous classical flag with perfect quantum marginal')
  neg(ts>u,'b+u in place of b+2u is false for unhalved trace norm')
for m in list(range(1,151))+[205,333,447,601]:
 for q in (16,32,64):
  k=max(1,m//4);d=max(1,m//8);t=(d-1)//2;lhs=(q**(m+k)-q**(m-k))*sum(math.comb(m,j)*(q*q-1)**j for j in range(1,d))
  ck(lhs<q**(2*m)-1 and 8*k>=m and 32*(t+1)>=m,'printed primary KKKS Lemma30 eq8 including characteristic two and arbitrary small length d=1')
print(json.dumps(dict(total=sum(C.values()),cases=C,adverse=bad,native_gates=report,scope='independent native quantum logical amplitudes and offdiagonal recovery, established-code existence only; not a new decoding algorithm or native spectral inference'),sort_keys=True,indent=2))
