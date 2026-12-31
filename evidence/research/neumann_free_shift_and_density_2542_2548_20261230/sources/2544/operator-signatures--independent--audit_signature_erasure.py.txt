"""Independent finite counterexample search: actual four endpoint contractions, nonstationary signatures and two-ambiguity law."""
import numpy as np,itertools,math,json
from collections import Counter
C=Counter();M={}
rng=np.random.default_rng(9987)
def ck(k,v):
 if not bool(v):raise ArithmeticError(k)
 C[k]+=1
def peak(k,x):M[k]=max(M.get(k,0.),float(x))
def rand(sh):return rng.normal(size=sh)+1j*rng.normal(size=sh)
def weyl(n):
 j=np.arange(n); out=[]
 for p,r in itertools.product(range(n),repeat=2):
  out.append(np.diag(np.exp(2j*np.pi*p*j/n))@np.roll(np.eye(n),r,axis=0))
 return np.array(out)
for n in range(2,12):
 groups={}
 for a,b,c,d in itertools.product(range(n),repeat=4):
  sig=tuple((a==i)+(b==i)-(c==i)-(d==i) for i in range(n));groups.setdefault(sig,[]).append((a,b,c,d))
 for sig,tuples in groups.items():
  pos=sum(max(s,0) for s in sig)
  if pos==0:continue
  if pos==2:ck('no-spectator-fixed-multisets',len(tuples)<=4 and all(all(x not in tup[2:] for x in tup[:2]) for tup in tuples));continue
  i=sig.index(1);j=sig.index(-1);seen=set()
  for a,b,c,d in tuples:
   states=set()
   for sp in range(n):
    if sorted([i,sp])==sorted([a,b]) and sorted([j,sp])==sorted([c,d]):states.add(sp)
   ck('free-common-spectator-not-independent',len(states)==1);sp=states.pop()
   orientations=[(p,h) for p,h in itertools.product(range(2),repeat=2) if (a,b)==((i,sp) if p==0 else (sp,i)) and (c,d)==((j,sp) if h==0 else (sp,j))]
   ck('four-orientation-unambiguous-tie-break',len(orientations)>=1 and (min(orientations),sp) not in seen);seen.add((min(orientations),sp))
for n in (3,5,7,9):
 m=n*n;swap=np.eye(m).reshape(n,n,m).swapaxes(0,1).reshape(m,m)
 for trial in range(12):
  L=rng.integers(3,60);A=rand((n,n)); A/=np.linalg.norm(A,2); B=np.kron(A,A);pr=rng.choice(n,4,replace=(n<4))
  X=[]
  for j,(p,h) in enumerate(itertools.product(range(2),repeat=2)):
   xs=np.zeros((m,m),complex)
   for i,z in [(pr[0],pr[1]),(pr[2],pr[3])]:
    E=np.zeros((n,n),complex);E[i,z]=1;v=rand(n);v/=max(abs(v))*np.sqrt(L)
    xs+=np.kron(E,np.diag(v))
   X.append((swap if p else np.eye(m))@xs@(swap if h else np.eye(m)))
  for k,l in itertools.permutations(range(4),2):
   val=abs(np.vdot(X[k],B@X[l]@B.conj().T))
   ck('coherent-cross-swapped-Laue-bounds',val<=4/L+2e-13)
  E=rand((m,2))@rand((2,m));E/=np.linalg.norm(E)
  for xs in X:
   val=abs(np.vdot(E,B@xs@B.conj().T));ck('heavy-light-rank-vs-diffuse',val<=np.sqrt(2)*2/np.sqrt(L)+2e-13)
for n in (3,5):
 W=weyl(n);lab=np.array(list(itertools.product(range(n),repeat=2)))
 g=rand(n);g/=np.linalg.norm(g);G=W@g;K=np.einsum('bi,bj->bij',G,G.conj())/n
 h=lab/n+np.column_stack([.03*np.sin(2*np.pi*lab[:,1]/n),.053*np.cos(2*np.pi*lab[:,0]/n)])
 for D in (1,2,n):
  E=np.linalg.qr(rand((n,D)))[0];psi=E@rand((D,13));psi/=np.linalg.norm(psi,axis=0)
  p=rng.random(13);p/=p.sum();cond=abs(G.conj()@psi)**2/n
  ref=np.linalg.norm(G.conj()@E,axis=1)**2/(n*D)
  ck('rank-control-of-conditional-Gabor-readout',np.max(cond-D*ref[:,None])<2e-13)
  marginal=cond@p;mut=np.sum(cond*p*np.log(np.maximum(cond,1e-100)/marginal[:,None]))
  ck('Gabor-classical-mutual-information',mut<=np.log(D)+2e-13)
 for tr in range(6):
  X=rand((n*n,n*n));X/=np.linalg.norm(X);G2=np.kron(G,G);prob=abs(G2.conj()@X@G2.T)**2/n**4
  ck('full-Gabor-joint-normalization',abs(prob.sum()-1)<2e-13)
  for l in [(2,1),(1,-1),(-2,3)]:
   phase=np.exp(2j*np.pi*(h@l));tag=np.kron(phase,phase);v=np.sum(prob*tag[:,None]*tag[None,:].conj())
   A=np.einsum('b,bij->ij',phase,K);T=np.kron(A,A);v2=np.vdot(X,T@X@T.conj().T)
   err=abs(v-v2);peak('signed_four_endpoint_err',err);ck('exact-nonlinear-four-POVM-Fourier-contraction',err<3e-13)
   ck('wrong-unconjugated-incoming-witness',abs(v-np.vdot(X,T@X@T.T))>1e-8)
  # Coarse all-pairs Gabor histogram for total measurement, independent sum of two ambiguity laws.
  sidx=(lab[:,None,:]+lab[None,:,:]).reshape(n**4,2)%n
  dif=(sidx[:,None,:]-sidx[None,:,:])%n
  hist=np.bincount((n*dif[:,:,0]+dif[:,:,1]).ravel(),weights=prob.ravel(),minlength=n*n).reshape(n,n)
  coef=np.array([np.vdot(np.kron(W[a],W[b])/n,X) for a,b in itertools.product(range(n*n),repeat=2)])
  ch=np.bincount(n*sidx[:,0]+sidx[:,1],weights=abs(coef)**2,minlength=n*n).reshape(n,n)
  amb=(abs(G.conj()@g)**2/n).reshape(n,n)
  pred=np.fft.ifft2(np.fft.fft2(ch)*np.fft.fft2(amb)**2).real
  err=np.max(abs(pred-hist));peak('two-independent-ambiguities-convolution',err);ck('label-to-joint-positive-two-blur-exact',err<1e-13)
  ck('raw-unsmoothed-chord-not-the-POVM',np.max(abs(hist-ch))>1e-5)
print(json.dumps({'source':'ef87da9af89df80de26b651c3c5678c8bfd5e78d6779786fd4a0d92ce667e539','scope':'independent finite structural tests; does not establish a finite-dimensional universal leakage margin','counts':dict(C),'residuals':M},sort_keys=True,indent=2))
