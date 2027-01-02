"""Fresh peer exercise of Hilbert's signed character estimator. Not his missing old verifier or a canonical asymptotic trace calculation."""
from collections import Counter
import math, json, itertools, hashlib
from pathlib import Path
import numpy as np
rng=np.random.default_rng(12803)
c=Counter(); adv=Counter()
def ok(k,test,n=1):
 if not bool(np.all(test)):raise RuntimeError(k)
 c[k]+=int(n)
def eq(k,a,b,tol=4e-9):
 a,b=np.broadcast_arrays(a,b);ok(k,np.max(abs(1*a-1*b))<tol,a.size)
def bad(k,b):
 if bool(b):adv[k]+=1
def ishash(glob,h):
 p=next(iter(Path(".").glob(glob)));ok("pinned math source",hashlib.sha256(p.read_bytes()).hexdigest().startswith(h))
ishash("jan2-handoff/scan/turn-1241/root/native*","361c76ecd5bdce79eb325f7b53cbd50fd751e02bf60fa91aa3c025aea2a781b4")
ishash("neumann-20270101/turn-0027/allscale-author/native_all_scale*","d2cb7525")
L=np.array([[3,-4],[-2,3]],np.int64)
def probs(q):
 # dyadic shells retaining exact true cardinalities including the even antipode
 x=np.arange(q);dist=np.minimum(x,q-x);s=np.array([i.bit_length() for i in dist.tolist()]);h=np.bincount(s)
 z=1/(len(h)*h[s]);eq("proposal total",z.sum(),1);ok("proposal lower dyadic bound",np.min(z*(dist+1)*len(h))>=.499999999)
 return z
# U over Z/Q DFT of integer interval, then evaluate its two off-grid waves by TWO centered grid DFTs, then restrict and pull characters.
for d in (4,5,8,11,15,32):
 x=np.arange(d);center=(x+d//2)%d-d//2;E=np.exp(2j*np.pi*x[:,None]*x/d);pD=probs(d)
 for a in ((-4,3),(3,2),(-2,1)):
  Q=4*d*(1+sum(abs(k) for k in a))+1
  t=np.arange(Q);q=probs(Q);F=np.fft.fft(np.isin(t,center%Q))/Q;ok("auxiliary weighted coefficient bound",max(abs(F)/q)<2*(1+math.log2(Q)),Q)
  # np.fft on canonical centered values at their true residue indices (ties are negative).
  one=np.exp(2j*np.pi*t[:,None]*a[0]*center[None,:]/Q);two=np.exp(2j*np.pi*t[:,None]*a[1]*center[None,:]/Q)
  ef=np.fft.fft(one,axis=1)/d;eg=np.fft.fft(two,axis=1)/d
  Eq1=ef@E;Eq2=eg@E;eq("weighted DFT interpolation for centered lifts",Eq1,one);eq("weighted DFT interpolation for centered lifts",Eq2,two)
  for A,co in ((a[0],ef),(a[1],eg)):
   near=np.rint(t*A*d/Q).astype(int)%d;qd=pD[(x[None,:]-near[:,None])%d];ok("fractional-wave importance bound incl exact poles",np.all(abs(co)<=2*(1+math.log2(d))*qd+1e-10),Q*d)
  rec=(Eq1.T*F)@Eq2;score=a[0]*center[:,None]+a[1]*center[None,:];correct=(2*score>=-d)&(2*score<d)
  eq("exact prealias row expected sampled weight",rec,correct);bad("reduce row before test wrong",np.any(correct!=((score%d)>=-d/2)))
  bad("wrong use of ordinary noncentered coordinates",np.any(correct!=((2*(a[0]*x[:,None]+a[1]*x[None,:])>=-d)&(2*(a[0]*x[:,None]+a[1]*x[None,:])<d))))
def mu(n):
 if n==1:return 1
 for d in range(2,n+1):
  if n%d==0:return 0 if (n//d)%d==0 else -mu(n//d)
def group(B):
 d=abs(round(np.linalg.det(B)));x=np.indices((d,d)).reshape(2,-1).T
 return d,x[((x@B.T)%d==0).all(axis=1)]
def runs(c):
 m=len(c);R=[]
 for t in range(m):
  if c[t] and not c[t-1]:
   j=1
   while j<m and c[(t+j)%m]:j+=1
   R.append((t,j))
 return R
for m in range(1,4):
 B=np.linalg.matrix_power(L,m)-np.eye(2,dtype=np.int64);d,G=group(B);gr={tuple(v):i for i,v in enumerate(G)}
 rot=np.array([gr[tuple((L@v)%d)] for v in G]);pows=[np.arange(d)]
 for j in range(m):pows.append(rot[pows[-1]])
 a=np.arange(d);P=np.array(pows);per=np.min(np.where(P[1:]==a,np.arange(1,m+1)[:,None],m+1),axis=0);w=G.copy();w=(w+d//2)%d-d//2;clean=(w[rot]==w@L.T).all(axis=1);D=np.array([[gr[tuple((x-y)%d)] for y in G] for x in G])
 # DFT exhaustive all quotient characters, select by uniqueness of restrictions of ambient grid.
 tested=set();C=[]
 for i in range(d):
  for j in range(d):
   g=tuple(((i*G[:,0]+j*G[:,1])%d).tolist())
   if g not in tested:tested.add(g);C.append(g)
   if len(C)==d:break
  if len(C)==d:break
 FF=np.exp(2j*np.pi*np.array(C)/d);eq("full calibrated character group distinct",FF.conj().T@FF,d*np.eye(d))
 same=np.zeros((d,d),int); allsame=(per==0)[:,None]&np.ones((d,d),bool)
 for e in range(1,m+1):
  if m%e:continue
  ind=sum(mu(e//aa)*(P[aa]==a) for aa in range(1,e+1) if e%aa==0);eq("Möbius exact period incl improper",ind,per==e);S=(a[None,None,:]==P[:e,:,None]).sum(axis=0);same+=ind[:,None]*S
 for sh in P[:-1]:allsame[a,sh]=True
 eq("same geometry without multiplication by repeat index",same,allsame);bad("period-blind full graph sum overcounts",np.any(sum((a[None,:]==sh[:,None]).astype(int) for sh in P[:-1])!=same))
 counts=np.stack([sum(np.array([sum(j>=v for i,j in runs(clean[P[:-1,r]])) for r in a])[D[:,sh]] for sh in P[:-1]) for v in range(1,m+1)])
 beta=(1+.3*np.cos(np.min(P,axis=0)))*np.exp(2j*np.pi*np.mod(np.min(P,axis=0)**2+5,23)/23);beta/=np.linalg.norm(beta)
 # Original bare Gauss phases (actual directed W6 weights are tested separately by exact algebra).
 n=G@B.T//d;omega=n[:,0]*G[:,1]-n[:,1]*G[:,0];bare=np.exp(1j*np.pi*41*((n[:,0]*n[:,1]*d+omega)%(2*d))/d)/math.sqrt(d)
 for b in (beta,bare):
  bx=b[:,None]*b.conj()[None,:];p=FF@b
  for v in range(1,m+1):
   C=counts[v-1]; inds=(per==m)[:,None]&(per==m)[None,:]&~allsame
   for mask in (same,inds&(C>0),1-same-(inds&(C>0))):
    fc=(FF.conj()@mask@FF.T)/d**2;eq("full two calibrated complex return-pair characters exact finite identity",np.sum(fc*(p[:,None]*p.conj()[None,:])),np.sum(mask*bx),1e-7)
    bad("discarding measured phases does not recover same estimator",abs(np.sum(fc*(abs(p[:,None]*p[None,:])))-np.sum(mask*bx))>1e-5)
   for J in range(1,min(4,int(C.max())+1)+1):
    app=np.array([sum((-1)**(t+1)*math.comb(k,t) for t in range(1,J+1) if t<=k) for k in range(C.max()+1)])[C];err=(C>0).astype(int)-app
    ok("Boolean remainder identically zero at low load",np.all(err[C<=J]==0),np.count_nonzero(C<=J));ok("remainder normalization by polynomial",abs(err).max()<=max(1,(m**3)**J));bad("unconditional truncated inclusion-exclusion wrong",np.any(err))
   # guard from real propagation with exact half-open faces and entering/exiting failures.
   for r in a:
    seq=clean[P[:-1,r]]; R=runs(seq)
    for i in range(m):
     w0=w[P[i,r]]
     for ell in range(1,m+1):
      interior=(np.linalg.matrix_power(L,ell)@w0);prev=np.array([[3,4],[2,3]])@w0;after=L@interior
      inbox=lambda xx:np.all((-d<=2*xx)&(2*xx<d))
      actual=(i,ell) in R; eq("centered endpoint with both adjacent guard tests",actual,inbox(interior) and not inbox(prev) and not inbox(after))
      bad("omitting forward guard creates spurious flag",not actual and inbox(interior) and not inbox(prev))
for s in ('reduce row before test wrong','wrong use of ordinary noncentered coordinates','period-blind full graph sum overcounts','discarding measured phases does not recover same estimator','unconditional truncated inclusion-exclusion wrong','omitting forward guard creates spurious flag'):ok("required adverse "+s,adv[s]>0)
print(json.dumps({"total":sum(c.values()),"checks":dict(c),"adverse":dict(adv),"scope":"Fresh finite independent kernels for exact source 361c76ec, not Hilbert missing originals; no physical asymptotic identified."},indent=2,sort_keys=True))
