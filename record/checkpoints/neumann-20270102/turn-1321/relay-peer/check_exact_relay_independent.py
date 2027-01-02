"""Small true period groups and directed masks; complex weights test the Fourier/variational algebra, not the physical pressure."""
import hashlib,sys,itertools,collections,json,cmath,math
from pathlib import Path
import numpy as np
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1)
checks=collections.Counter(); negative=set(); records=[]
def ck(v,s):
 if not v:raise ArithmeticError(s)
 checks[s]+=1
A=(3,-4,-2,3)
def act(z):return A[0]*z[0]+A[1]*z[1],A[2]*z[0]+A[3]*z[1]
def period_matrix(m):
 b=(1,0);d=(0,1)
 for _ in range(m):b=act(b);d=act(d)
 return b[0]-1,d[0],b[1],d[1]-1
for m in (2,3):
 a,b,c,d=period_matrix(m);D=abs(a*d-b*c);gens=((d,-c),(-b,a));G={(0,0)};todo=list(G)
 while todo:
  x=todo.pop()
  for g in gens:
   u=((x[0]+g[0])%D,(x[1]+g[1])%D)
   if u not in G: G.add(u);todo.append(u)
 X=sorted(G);points=np.array(X);qs={};i=0
 while len(qs)<D:
  for k,l in [(k,i) for k in range(i+1)]+[(i,l) for l in range(i)]:
   u=tuple((k*g[0]+l*g[1])%D for g in gens);qs.setdefault(u,(k,l))
  i+=1
  if i>D:raise ValueError('dual generation')
 F=np.exp(2j*np.pi*(np.array(list(qs.values()))@points.T%D)/D);eye=np.eye(D);ck(np.max(abs(F@F.T.conj()/D-eye))<5e-14,'full true toral character table')
 def cycl(x):
  v=x;O=[]
  for j in range(m):O.append(v);v=tuple(t%D for t in act(v))
  return O
 def ctr(x):return tuple((t+D//2)%D-D//2 for t in x)
 O={x:cycl(x) for x in X}; prim={x for x in X if len(set(O[x]))==m}; rh={}
 for x in X:
  o=tuple(map(ctr,O[x]));fl=[act(o[j])==o[(j+1)%m] for j in range(m)]
  rh[x]=m if all(fl) else max([0]+[k for j in range(m) for k in range(1,m) if all(fl[(j+w)%m] for w in range(k))])
 out={}
 for i,x in enumerate(X):
  for j,z in enumerate(X):
   out[i,j]=max(rh[((x[0]-w[0])%D,(x[1]-w[1])%D)] for w in O[z])
 # Deterministic reroot invariant unequal complex amplitudes, Z=1 exactly before floating eval.
 for seed in range(3):
  bvec=np.array([cmath.exp(2j*np.pi*((min(O[x])[0]+(seed+2)*min(O[x])[1])%D)/D)*(1+.4*((min(O[x])[0]+2*seed*min(O[x])[1])%11)/11) for x in X]);bvec/=np.linalg.norm(bvec);p=F@bvec;P=p[:,None]*p.conj()
  for v in range(1,m+1):
   mask=np.array([[z not in O[x] and not(x in prim and z in prim and out[i,j]>=v) for j,z in enumerate(X)] for i,x in enumerate(X)],float)
   B=(bvec[:,None]*bvec.conj())*mask;K=F@B@F.conj().T
   H=(B+B.conj().T)/2;Hs=(K+K.conj().T)/(2*D);e=np.linalg.eigvalsh(H)
   ck(np.max(abs(np.linalg.eigvalsh(Hs)-e))<3e-13,'root to pin Hermitian spectrum invariant')
   ck(abs(np.trace(H))+abs(np.trace(Hs))<5e-13,'zero native root diagonal is zero Fourier operator trace')
   relay=K@K.conj().T/D;f=(bvec[:,None]*bvec.conj())*((mask*abs(bvec)**2)@mask.T);ck(np.max(abs(relay-F@f@F.conj().T))<3e-12,'third root shared exactly in two links')
   err=np.linalg.norm(K-P,axis=1)/math.sqrt(D);ca=(np.abs(p[:,None])*err[None,:]+err[:,None]*np.abs(p)+err[:,None]*err)
   for a0,b0 in itertools.product(range(0,D,max(1,D//25)),repeat=2):ck(abs(relay[a0,b0]-P[a0,b0])<=ca[a0,b0]+2e-12,'two prescribed pins, finite mixed and squared row error')
   eps=np.linalg.norm(B-bvec[:,None]*bvec.conj());neg=e[e<0];ck(sum(neg**2)<=eps*eps+1e-12,'negative Hilbert Schmidt mass');ck(-neg.sum()>=1-eps-1e-12,'negative trace mass');ck(min(e)>=-eps-1e-12,'no hard negative outlier')
   S=[];jj=[i for i,x in enumerate(X) if x in prim]
   for i in jj:
    if all(mask[i,j]*mask[j,i] for j in S):S.append(i)
   if len(S)>1:
    ey=-min(abs(bvec[S])**2);ck(e[len(S)-2]<=ey+1e-13,'physical Hermitian compression negative minmax')
    sub=H[np.ix_(S,S)];bb=bvec[S];ck(np.max(abs(sub-(bb[:,None]*bb.conj()-np.diag(abs(bb)**2))))<1e-14,'exact compression keeps complex phases')
   if np.max(abs(K@K/D-relay))>1e-5:negative.add('R squared instead of RR star')
   if np.max(abs(relay-abs(K)**2))>1e-5:negative.add('pointwise intensity instead of relay')
   if np.max(abs(Hs-Hs.conj()))>1e-5:negative.add('suppressed phases change form')
   if np.max(abs(K-K.conj().T))>1e-5:negative.add('raw half-open true kernel need not be Hermitian')
   if seed==0:records.append(dict(m=m,v=v,order=D,primitive=len(prim),S=len(S),negative=int((e< -1e-12).sum()),directed_entries=int((mask!=mask.T).sum())))
# An abstract directed-tie control remains independent of whether the genuine m=2,3 fixture contains one.
w=np.array([1,1j,-.4+.2j]);M=np.array([[0,1,1],[0,0,1],[1,1,0]]);K=(w[:,None]*w.conj())*M
ck(np.max(abs(K@K.conj().T-K@K))>0.1,'oriented-mask R^2 killed');negative.add('asymmetric tie surrogate: RR* not R^2')
# Both rendering states read by exact source SHA -- rendering-only replacement.
s=Path(__file__).resolve().parents[2]/'jan2-signed-residual'
old=(s/'native_cold_complement_relay_projector_and_exponential_negative_inertia.md').read_bytes();new=(s/'native_cold_complement_relay_projector_and_exponential_negative_inertia_render.md').read_bytes()
ck(hashlib.sha256(old).hexdigest()=='91044870998df62ce5f0ace40a431f14c9bc33ab3777ddbcb3294fe55e6b7d43','unmodified exact original')
ck(hashlib.sha256(new).hexdigest()=='7aab8ee711381a32afec7d8c7679844bf3442d08a6cfba8cb3fa908d0cf5c13d','exact canonical renderer')
ck(old.count(bytes([13]))==1 and new==old.replace(b'{'+bytes([13])+b'm primitive}',b'\\mathrm{primitive}'),'sole mathematical token remains primitive')
print(json.dumps(dict(total=sum(checks.values()),groups=records,sections=checks,adverse=sorted(negative)),sort_keys=True,indent=2))
