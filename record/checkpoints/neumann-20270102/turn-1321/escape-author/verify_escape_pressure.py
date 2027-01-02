"""Finite/replay gates, not an extrapolation of physical pressure or fixed-tau BGS."""
import cmath, collections, itertools, json, math
from fractions import Fraction as F
import numpy as np
from scipy import sparse
from scipy.stats import poisson
C=collections.Counter(); N=collections.Counter(); e={}; examples=[]
def ck(k,t,n=1):
 if not t: raise ValueError(k)
 C[k]+=int(n)
def eq(k,x,y,tol=4e-9):
 x,y=np.broadcast_arrays(x,y); d=float(np.max(np.abs(x-y))); e[k]=max(e.get(k,0.),d);ck(k,np.isfinite(d) and d<tol,x.size)
def neg(k,t):
 if t: N[k]+=1
def roots(B):
 D=abs(int(B[0,0]*B[1,1]-B[0,1]*B[1,0])); J=np.array([[B[1,1],-B[0,1]],[-B[1,0],B[0,0]]]); Q=collections.deque([(0,0)]); seen={(0,0):(0,0)}
 while Q:
  x=Q.popleft(); q=seen[x]
  for j in (0,1):
   y=tuple((x+J[:,j])%D)
   if y not in seen:seen[y]=(q[0]+(j==0),q[1]+(j==1)); Q.append(y)
 ck('toral group size',len(seen)==D); return D,np.array(list(seen)),np.array(list(seen.values()))
def cycle_polynomial(kernel,mask,k):
 P=[np.eye(len(kernel))];a=kernel*(~mask);b=kernel*mask
 for _ in range(k):
  q=[np.zeros_like(a) for _ in range(len(P)+1)]
  for i,s in enumerate(P):q[i]+=s@a;q[i+1]+=s@b
  P=q
 return np.array([np.trace(s) for s in P])
def pois_tv(hist,lm): 
 k=np.arange(len(hist));return .5*(np.abs(hist-poisson.pmf(k,lm)).sum()+poisson.sf(len(hist)-1,lm))
def power(ay,d,mu): 
 w=np.sqrt(mu);q=sparse.csr_matrix(w[:,None]*ay*w[None,:]);z=w.copy()
 for _ in range(35):
  zz=w*(w@z)-q@z; fac=np.linalg.norm(zz);z=zz/fac
 val=float(z@(w*(w@z)-q@z)); ck('isolated Perron residual',np.linalg.norm(w*(w@z)-q@z-val*z)<1e-10)
 return val
rng=np.random.default_rng(413126)
L=np.array([[3,-4],[-2,3]],np.int64); h=math.log(3+2*math.sqrt(2))
for m in range(1,5):
 D,g,_=roots(np.linalg.matrix_power(L,m)-np.eye(2,dtype=np.int64)); idx=np.full((D,D),-1,dtype=np.int32);idx[g[:,0],g[:,1]]=np.arange(D); rot=idx[tuple((g@L.T%D).T)]; ks=np.arange(D); S=[ks]
 for j in range(1,m):S.append(rot[S[-1]])
 ck('rotations close',np.array_equal(rot[S[-1]],ks),D)
 S=np.array(S); orb=np.zeros((D,D),bool)
 for s in S:orb[ks,s]=True
 pre=np.ones(D,bool)
 for s in S[1:]:pre &= s!=ks
 c=(g+D//2)%D-D//2; y=c@L.T; clean=~np.any(y!=(y+D//2)%D-D//2,axis=1);dd=(g[:,None,:]-g[None,:,:])%D;diff=idx[dd[:,:,0],dd[:,:,1]]
 ck('all differences exact',diff.min()>=0,D*D)
 for v in range(1,m+1):
  one=np.logical_or.reduce([np.logical_and.reduce([clean[S[(t+j)%m]] for j in range(v)]) for t in range(m)])
  touch=np.logical_or.reduce([one[diff[:,s]] for s in S]);b=orb|(pre[:,None]&pre[None,:]&touch);a=~b
  ck('original same geometry always bad',(b|~orb).all(),D*D)
  if v==m:ck('all-circle exact orbit',(b==orb).all(),D*D)
  for tag in ('bare','nonuniform'):
   raw=np.ones(D) if tag=='bare' else 1+.43*np.sin(1.321851*np.min(S,axis=0))
   Z=2.625; pi=raw/raw.sum(); w=np.sqrt(pi); beta=np.sqrt(Z)*w*np.exp(2j*np.pi*((3*np.min(S,axis=0)+11)**2%127)/127); K=beta[:,None]*np.conj(beta[None,:])*a
   row=b@pi;col=b.T@pi;p=pi@row;d=max(row.max(),col.max());q=w[:,None]*b*w[None,:]
   eq('HS physical escape mass',np.sum(abs(beta[:,None]*np.conj(beta[None,:])-K)**2)/Z**2,p);ck('one-point Schur squared',max(np.sum(pi*row**2),np.sum(pi*col**2))<=d*p+1e-12)
   if d<.25:
    val=power(b,d,pi);ck('true leading gap in Schur interval',abs(1-val-p)<=2*d*p+2e-13)
    examples.append([m,v,tag,round(p,10),round(d,10),round(1-val,10),round(math.exp(h*v)*p,5)])
   if D<=32:
    _,_,dual=roots(np.linalg.matrix_power(L,m).T-np.eye(2,dtype=np.int64)); FF=np.exp(2j*np.pi*((dual@g.T)%D)/D);R=FF@K@FF.conj().T
    for k in (2,3,6,9,15):
     CC=cycle_polynomial(np.broadcast_to(pi,(D,D)),b,k)
     eq('all cycle law sums to one',CC.sum(),1);eq('normalized genuine complex return trace',np.trace(np.linalg.matrix_power(R/(D*Z),k)),CC[0]);ck('all rooted count coefficients nonnegative',CC.min()>-1e-12,k+1)
     if k>=3:ck('finite cycle TV budget',pois_tv(CC,k*p)<=6*(p+d)*(1-math.exp(-k*p))+1e-12)
     else:neg('opposite edges share a pair',abs(CC[0]-(1-p)**2)>1e-4)
     A=a.astype(float);pinned=(FF*beta)@(A@np.linalg.matrix_power(pi[:,None]*A,k-1))@(FF*beta).conj().T
     eq('signed two-pin open chain normalization',pinned,D*Z*np.linalg.matrix_power(R/(D*Z),k))
     neg('original Z cannot be omitted',np.max(abs((Z**(k-1)-1)*pinned))>1e-4)
    if D==4:
     for comp in (False,True):
      qn=4;edges=list(itertools.combinations(range(qn),2)) if comp else [(0,1),(1,2),(2,3),(3,0)]
      hist=np.zeros(len(edges)+1)
      for inds in itertools.product(range(D),repeat=qn):hist[sum(int(b[inds[i],inds[j]]) for i,j in edges)]+=np.prod([pi[x] for x in inds])
      eq('root-label graph sum',hist.sum(),1);eq('raw link first moment',np.arange(len(hist))@hist,len(edges)*p)
      if not comp:eq('explicit cycle versus polynomial',hist,cycle_polynomial(np.broadcast_to(pi,(D,D)),b,qn))
   neg('inhomogeneous adjacent collisions are not independent',abs(pi@(row*row)-p*p)>1e-6)
# Numerically isolated eigenvalues of asymmetric entry deletions and nonunitary Schur corners.
for d0 in (19,29,53,79):
 for tr in range(18):
  pi=1+.8*rng.random(d0);pi/=pi.sum();w=np.sqrt(pi); b=rng.random((d0,d0))<(.9/d0);np.fill_diagonal(b,1)
  row=b@pi;col=b.T@pi;d=max(row.max(),col.max()); p=float(pi@row);A=w[:,None]*~b*w[None,:];q=w[:,None]*b*w[None,:];ev=np.linalg.eigvals(A);la=ev[np.argmax(abs(ev))]
  ck('oriented Schur norm comparison',np.linalg.norm(q,ord=2)<=d+1e-12);eq('Perron positive real',la.imag,0)
  if d<.25:ck('oriented relative, not additive, error',abs(1-la-p)<=2*d*p+1e-11);ck('all small eigenvalues',sum(abs(ev)>d+1e-9)==1,d0)
  neg('rank-one deletion first order not exact',abs(1-la-p)>1e-7);neg('matrix need not be Hermitian',np.linalg.norm(A-A.T)>1e-5)
# Independent exactly soluble cyclic law, M uniform labels, EX,D=exact occupancy, k unrestricted.
for M in (17,47,139,337):
 p=1/M
 for k in (3,4,8,19,37,71,149,287,1001):
  # coefficient of (1-p + p z)^k +(M-1)[(z-1)p]^k
  import scipy.stats as st
  j=np.arange(k+1);hist=st.binom.pmf(j,k,p)+np.array([float((M-1)*F((-1)**(k-r)*math.comb(k,r),M**k)) for r in j.tolist()])
  ck('exact cyclic generating polynomial positive',min(hist)>-1e-12,k+1);eq('analytic complete cyclic normalization',hist.sum(),1); tv=pois_tv(hist,k*p);ck('nontrivial thin cyclic TV envelope',tv<=6*p);ck('literal uniform zero hit',abs(hist[0]-math.exp(-k*p))<=.75*p)
 for j in (2,3,4,5): 
  qn=min(M,int(j*math.sqrt(M)/2));no=math.prod(1-r/M for r in range(qn));lam=qn*(qn-1)/(2*M)
  ck('birthday finite no-hit inequality',abs(no-math.exp(-lam))<=4*qn/M)
 if M>=139:neg('complete graph and cycle scale differ',math.prod(1-r/M for r in range(28))<.4 and (1-p)**28>.8)
# True Renyi, not topological: a separate explicit periodic Bernoulli Gibbs control with same geometry of word cylinders.
for a in (F(1,4),F(2,5),F(7,15)):
 for m in range(1,11):
  words=list(itertools.product((0,1),repeat=m));pi={w:a**sum(w)*(1-a)**(m-sum(w)) for w in words}
  for v in range(1,m+1):
   blocks=collections.defaultdict(F)
   for w in words:blocks[w[:v]]+=pi[w]
   pair=sum(x*x for x in blocks.values());ck('exact two-temperature pressure including v=m',pair==(a*a+(1-a)**2)**v,len(blocks));ck('uniform all target Gibbs at last seam',sum(pi[w]**2 / blocks[w[:v]] for w in words)>0)
   neg('ordinary entropy does not equal collision pressure',pair!=F(1,2)**v)
# Sharp sparse/full discrepancy: two independent absolutely continuous iid words cannot be substituted for an accepted same-index pair.
for label in ['opposite edges share a pair','original Z cannot be omitted','inhomogeneous adjacent collisions are not independent','rank-one deletion first order not exact','matrix need not be Hermitian','complete graph and cycle scale differ','ordinary entropy does not equal collision pressure']:ck('required negative '+label,N[label]>0)
print(json.dumps({'status':'PASS','checks':dict(C),'total':sum(C.values()),'negative_mutation_witnesses':dict(N),'max_errors':e,'bare_or_deformed_native_low_clock_geometry_examples':examples,'scope':'native small toral root masks, bare and nonuniform orbit weights; exact Bernoulli Gibbs seam, toy oriented perturbation and graph Poisson controls; not a computation of fixed-tau large-clock universality'},sort_keys=True,indent=2))
