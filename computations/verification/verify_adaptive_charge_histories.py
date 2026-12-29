"""Finite mechanical checks for coherent records, window weights and entropy increments."""
import sys
if not __debug__:raise SystemExit('REFUSED: optimized interpreter')
import numpy as np,itertools as it,math,random,json
from fractions import Fraction as Rat
C={};rng=np.random.default_rng(20261230);rg=random.Random(920)
def ck(x,s):
 if not x:raise ValueError(s)
def cnt(k,n=1):C[k]=C.get(k,0)+int(n)
def adj(x):return x.conj().T
def U(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q*np.exp(-1j*np.angle(np.diag(r)))
def sr(x):
 w,h=np.linalg.eigh((x+adj(x))/2);return (h*np.sqrt(np.maximum(0,w)))@adj(h)
def ent(a):
 a=np.array(a);p=a[a>1e-14];return -float(p@np.log(p))
def vn(x):return ent(np.linalg.eigvalsh((x+adj(x))/2))
def td(x,y):return np.abs(np.linalg.eigvalsh(x-y)).sum()/2
def hb(x):return ent([max(0,min(1,x)),max(0,min(1,1-x))])
def gram(dic,rho):
 items=list(dic.values());return np.array([[np.trace(x@rho@adj(y)) for y in items] for x in items])
# True signed powers of a finite cyclic quantum map; measured effect families
# are physical square roots of one common perturbed base PVM, not unrelated CPTP maps.
for n in (4,7,10):
 v=np.roll(np.eye(n),1,axis=0);fs=np.fft.fft(np.eye(n))/math.sqrt(n)
 DD=[np.diag(np.arange(n)%2==j).astype(complex) for j in range(2)]
 for h in (.0001,.02,.15):
  y=U(n);w=y@np.diag(np.exp(1j*h*(np.arange(n)/n)))@adj(y)
  EE=[(1-h)*w@x@adj(w)+h*np.trace(x).real/n*np.eye(n) for x in DD]
  F={};A={};scores=[]
  for s in (-2,-1,0,1,2):
   u=np.linalg.matrix_power(v,s);F[s]=[adj(u)@x@u for x in DD]
   A[s]=[adj(u)@sr(e)@u for e in EE]
   su=sum(np.trace(f@a@a).real for f,a in zip(F[s],A[s]))/n
   diff=sum(np.linalg.norm(f-a)**2 for f,a in zip(F[s],A[s]))/n
   ck(diff<=2*(1-su)+1e-10,'square root Kraus agreement');scores.append(diff);cnt('kraus_overlap_checks')
  for adaptive in (False,True):
   da={():np.eye(n)};df={():np.eye(n)};old={}
   for t in range(4):
    a0={};f0={};step=0
    for H,p in da.items():
     s=(-2+t) if not adaptive else ((sum((i+1)*x for i,x in enumerate(H))+t)%5)-2
     for z in range(2):
      a0[H+(z,)]=A[s][z]@p;f0[H+(z,)]=F[s][z]@df[H]
      step+=np.linalg.norm((A[s][z]-F[s][z])@df[H])**2/n
    ck(step<=(sum(scores) if adaptive else max(scores))+1e-9,'adaptive branch budget')
    da,df=a0,f0;ck(np.linalg.norm(sum(df.values())-np.eye(n))<1e-10,'ideal partition')
    dist=math.sqrt(sum(np.linalg.norm(da[H]-df[H])**2/n for H in da))
    ck(dist<=(t+1)*(sum(scores) if adaptive else max(scores))**.5+1e-9,'whole controlled telescope');cnt('adaptive_coherent_telescopes')
    for rank in (1,max(2,n//2),n):
     x=fs[:,:rank];rho=x@adj(x)/rank;G=gram(da,rho);K=gram(df,rho)
     ck(np.linalg.norm(K-np.diag(np.diag(K)))<1e-10,'diagonal ideal hidden law')
     err=td(G,K);bound=dist*math.sqrt(n/rank)
     ck(err<=bound+1e-9 and abs(np.trace(G).real-1)<1e-9,'purification vs actual record')
     err=min(max(0,err),1.)
     ck(abs(vn(G)-vn(K))<=err*math.log(len(da))+hb(err)+1e-7,'quantum entropy continuity')
     if rank in old:
      gg,kk,bb=old[rank];D=vn(G)-vn(gg);D1=vn(K)-vn(kk)
      ck(abs(D-D1)<=err*math.log(len(da))+hb(err)+bb+1e-7,'entropy increment')
      if not adaptive:
       GP=np.trace(G.reshape(len(gg),2,len(gg),2),axis1=1,axis2=3)
       ck(np.linalg.norm(GP-gg)<1e-8,'nonadaptive stationary marginal')
     old[rank]=(G,K,err*math.log(len(da))+hb(err));cnt('window_conditional_record_controls')
# Classical conditional entropy continuity must not pay the size of the history.
for n in (2,3,7,20,100,1000):
 for q in (2,3,9):
  for eps in (.0001,.05,.22,.85):
   cs=rng.exponential(size=(n,q));cs/=cs.sum()
   a=rng.exponential(size=(n,q));a/=a.sum()
   b=rng.exponential(size=(n,q));b/=b.sum()
   p=(1-eps)*cs+eps*a;r=(1-eps)*cs+eps*b;delta=abs(p-r).sum()/2
   hc=lambda x:ent(x.flatten())-ent(x.sum(axis=1))
   ck(abs(hc(p)-hc(r))<=delta*math.log(q)+hb(delta)+1e-10,'last-symbol continuity')
   cnt('large_conditioning_alphabet')
# Exact finite partition selection and all query feedback is one deterministic
# map on a single hidden word (no stochastic fresh phase).
for d in (3,5,9):
 w=[Rat(i+1,d*(d+1)//2) for i in range(d)];v=list(reversed(w));tv=sum(abs(a-b) for a,b in zip(w,v))/2
 for r in range(1,9):
  p={};q={}
  for i in range(d):
   H=()
   for s in range(r):H+=((i+sum(H)+s)%3,)
   p[H]=p.get(H,0)+w[i];q[H]=q.get(H,0)+v[i]
  ck(sum(abs(p[x]-q[x]) for x in p)/2<=tv,'exact record TV once');cnt('exact_feedback_record_couplings')
# Negative: two instruments may have exactly the same POVM but different
# repeated outcome laws. A second reading distinguishes a reset/flip from Lüders.
I=np.eye(2);P=[np.diag([1.,0.]),np.diag([0.,1.])];X=np.flip(I,axis=0);K=[X@p for p in P]
law=lambda ops: [np.linalg.norm(b@a)**2/2 for a in ops for b in ops]
ck(all(np.allclose(adj(k)@k,p) for k,p in zip(K,P)) and sum(abs(a-b) for a,b in zip(law(K),law(P)))/2==1,'same effects opposite history')
cnt('non_Luders_negative')
# Finite-time entropy can be positive, then saturates exactly; no infinite-time
# at fixed Hilbert dimension conclusion is licensed.
for k in range(2,10):
 seq=list(it.product((0,1),repeat=k));prev=0
 for m in range(1,k+3):
  groups={}
  for word in seq:
   H=tuple(word[i%k] for i in range(m));groups[H]=groups.get(H,0)+1
  en=ent(np.array(list(groups.values()))/len(seq))
  ck(abs(en-prev-(math.log(2) if m<=k else 0))<1e-10,'finite-time saturation');prev=en;cnt('rotating_word_increments')
print(json.dumps({'status':'PASS','coverage':C,'boundary':'finite physical instruments/linear comparators and exact scalar controls; native entropy limit remains analytic'},sort_keys=True))
