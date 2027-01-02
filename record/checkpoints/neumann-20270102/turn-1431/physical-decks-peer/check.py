"""Fresh focused check of four flat endpoints for the literal FM001 cocycle; see review."""
import numpy as np,math,itertools,random,collections,hashlib
from pathlib import Path
C=collections.Counter();neg=collections.Counter();rng=random.Random(277529)
def ck(k,t):
 if not t:raise AssertionError(k)
 C[k]+=1
def witness(k,t):
 if t:neg[k]+=1
def mul(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def negv(a):return tuple(-x for x in a)
I=((1,0),(0,1));L=((3,-4),(-2,3));Li=((3,4),(2,3));lmb=3+2*math.sqrt(2)
def power(n):
 A=L if n>=0 else Li;t=abs(n);Y=I
 while t:
  if t&1:Y=mul(Y,A)
  A=mul(A,A);t//=2
 return Y
def invroot(h):
 (a,b),(c,d)=power(h);a+=1;d+=1;det=a*d-b*c
 if det<=0:raise ValueError('orientation')
 return ((d,-b),(-c,a)),det
def rem(x,D):return tuple(a%D for a in x)
def centered(x,D):return tuple((a+D//2)%D-D//2 for a in x)
def path(seed,h,D):
 w=rem(seed,D);out=[w]
 for _ in range(2*h):
  w=rem(mv(L,w),D);out.append(w)
 return out
def deck(n,z):
 a,b=z;j=np.arange(n);D=np.zeros((n,n),dtype=complex);D[j,(j+a)%n]=np.exp(-1j*np.pi*((b*(2*j+a))%(2*n))/n)
 return D
def bare(n):
 j,k=np.indices((n,n));return np.exp(2j*np.pi*(-pow(8,-1,n)*(3*j*j-2*j*k+3*k*k)%n)/n)/np.sqrt(n)
def physical(n,tau,x):
 j=np.arange(n);t=(j+x[0])/n
 def env(t):return (1-np.cos(14*np.pi*t))*(1+np.cos(2*np.pi*t))
 u=env(t);v=np.diag(np.cos(14*np.pi*t)+u*.1+u*np.sin(2*np.pi*t)*.01-.1).astype(complex)
 for l in (-1,1):v[j,(j+l)%n]+=env(t+l/(2*n)+.5)*(-3-4j*l)*np.exp(2j*np.pi*l*x[1]/n)*.001
 w,P=np.linalg.eigh(v);return (P*np.exp(1j*n*tau*w))@P.conj().T
def arc(n,tau,arr,D,a,e):
 V=np.eye(n);M=bare(n)
 for j in range(a,e):
  raw=mv(L,arr[j]);k=tuple(x//D for x in raw);out=arr[j+1]
  U=physical(n,tau,tuple(x/D for x in out))@deck(n,negv(k))@M;V=U@V
 return V
def proj(A,B):
 s=np.vdot(A,B);phase=s/abs(s) if abs(s)>1e-8 else 1
 return np.linalg.norm(B-phase*A,2),phase
def trace(Y,Q,X,P):return np.trace(Y.conj().T@Q@X@P)/len(X)
def exact_deck(own,full,t,D):
 d=centered(sub(full[t],own[t]),D);k=tuple((a+u-b)//D for a,u,b in zip(own[t],d,full[t]));ck('half-open endpoints agree as exact rational lifts',add(own[t],d)==tuple(x+D*y for x,y in zip(full[t],k)) and max(map(abs,k))<=1);return d,k
rmax=0;worst=0;strong=0;window_ratio=0;summed=0;cyclic=0;configs=[]
for m,ell,n in [(2,8,3),(3,10,5),(5,8,5),(8,8,3),(13,8,3),(3,8,41)]:
 h=m*ell;Ai,D=invroot(h)
 for bs in [(0,0),(4,-3)]:
  base=mv(Ai,bs)
  for rep in range(2):
   labs=[(rng.randrange(-2,3),rng.randrange(-2,3)) if i%3 else (0,0) for i in range(m)]
   deltas=[mv(power(-(i*ell+ell//2)),mv(Ai,b)) for i,b in enumerate(labs)]
   allt=path(tuple(base[k]+sum(d[k] for d in deltas) for k in range(2)),h,D)
   for i in (list(range(m)) if n!=41 else [0,2]):
    own=path(add(base,deltas[i]),h,D);a=i*ell;b=a+ell
    tails=[]
    for u in range(a,b+1):
     d,_=exact_deck(own,allt,u,D);dn,_=exact_deck(own,allt,u+h,D)
     ck('opposed perturbation restores exact sign modulo integers',rem(add(d,dn),D)==(0,0))
     ck('non-own remote winds have a unique small real displacement',max(map(abs,d))/D < 6*max(1,max(max(map(abs,k)) for k in labs))*lmb**(-ell//2)/(1-lmb**(-ell)))
     if u>a:ck('non-own stable lifts obey exact L between local cuts',mv(L,prev)==d)
     prev=d;tails.append(max(map(abs,d))/D)
    for tau in ([1e-80,.012] if n!=41 else [1e-80,.001]):
     PP,QQ=arc(n,tau,allt,D,a,b),arc(n,tau,allt,D,a+h,b+h)
     P,Q=arc(n,tau,own,D,a,b),arc(n,tau,own,D,a+h,b+h)
     ds=[exact_deck(own,allt,u,D)[1] for u in [a,b,a+h,b+h]];U,W,V,T=[deck(n,negv(k)) for k in ds]
     P0=W@P@U.conj().T;Q0=T@Q@V.conj().T
     ep,p=proj(P0,PP);eq,q=proj(Q0,QQ);bound=650*abs(tau)*sum(tails)+9e-13
     ck('actual positive/negative FM001 open transfers including all four signed decks',max(ep,eq)<=bound)
     rmax=max(rmax,max(ep,eq));worst=max(worst,max(ep,eq)/bound)
     # Dense/rank-one test separately; the large HS-unit probe need never be an OP contraction.
     for jump in [0,1]:
      X=np.eye(n) if jump==0 else np.eye(n,dtype=complex)[[0]].T@np.eye(n,dtype=complex)[[1]]*np.sqrt(n)
      Y=QQ@X@PP
      XB=V.conj().T@X@W;YB=T.conj().T@Y@U
      z=trace(Y,QQ,X,PP);z0=trace(YB,Q,XB,P)
      ck('pair of transported tests obeys uncompressed HS inequality',abs(z-p*q*z0)<=ep+eq+9e-13)
      ck('two scalar phases disappear only after the actual whole modulus',abs(z)**2<=2*abs(z0)**2+8*(max(ep,eq)+9e-13)**2+2e-13)
      witness('dropping the middle compared identity bridge loses a real response',jump==0 and abs(z0)>0.98 and abs(trace(YB,Q,np.eye(n),P))<.1)
     witness('at least one correct small-lift deck cannot be discarded',max(proj(P,PP)[0],proj(Q,QQ)[0])>.7)
     witness('reversing nontrivial endpoint deck orientation has an order-one error',max(proj(W.conj().T@P@U,PP)[0],proj(T.conj().T@Q@V,QQ)[0])>.7)
     strong+=int(tau>1e-3 and max(ep,eq)>1e-8);summed+=1
# Exact interval packing lower bound on distance plus direct geometric tail at the ends. Last row >1000 physical pulse windows.
for m in [2,3,7,23,257,1001,2048]:
 for J in [1,2,7]:
  ell=16*J;h=m*ell;sites=[q*ell+ell//2 for q in range(m)]
  for t in range(ell+1):
   s=sum(lmb**(-min((t-u)%h,(u-t)%h)) for u in sites[1:])
   bound=2*lmb**(-ell//2)/(1-lmb**(-ell));ck('uniform geometric envelope does not spend the total window count',s<bound*(1+1e-14));window_ratio=max(window_ratio,s/bound);cyclic+=1
for key in ['dropping the middle compared identity bridge loses a real response','at least one correct small-lift deck cannot be discarded','reversing nontrivial endpoint deck orientation has an order-one error']:ck('required adverse witness '+key,neg[key]>0)
ck('nonliteral stress resolves the local perturbation, not roundoff',strong>0)
import json
print(json.dumps(dict(proof='6ec47d08475a156002cf8b0da32401a5523d8fe793844fdf47cff2561434bc00',related='029f5271e4e6f9de61a880f037ddf6e31e0a5db4843beaabb7768a14a9b1040b',count=sum(C.values()),checks=C,negative=dict(neg),native_window_experiments=summed,geometric_tail_controls=cyclic,literal_note='At literal strength only the nontrivial endpoint Weyls are numerically resolved; the smooth part is stressed at nonliteral tau, using the same physical FM001 symbol.',resolved_dynamics_stresses=strong,maximum_projective_error=float(rmax),maximum_fraction_of_prescribed_local_budget=float(worst),largest_geometric_ratio=window_ratio),sort_keys=True,indent=2))
