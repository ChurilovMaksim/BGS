import numpy as np,json,itertools
from scipy import sparse
rng=np.random.default_rng(20270102+1830)
M2=np.array([[3,4],[2,3]],dtype=np.int64)
M4=np.block([[M2,np.zeros((2,2),dtype=np.int64)],[np.zeros((2,2),dtype=np.int64),np.array([[2,1],[1,1]],dtype=np.int64)]])
counts={'exact_word_path':0,'positivity':0,'rank_one':0,'annular_visit':0}
maxerr={'trace':0.,'neg':0.,'rank_one':0.}; illustrations={}
for M,rs in ((M2,(8,16,24)),(M4,(2,3,4))):
 d=len(M)
 for R in rs:
  K=[];w=[]
  for k in itertools.product(range(-R,R+1),repeat=d):
   rho=np.linalg.norm(k)/R
   if .22<rho<1:
    K.append(k);w.append(np.sin(np.pi*(rho-.22)/.78)**2)
  K=np.array(K,dtype=np.int64);w=np.array(w);idx={tuple(k):i for i,k in enumerate(K)}
  # Fourier Koopman orientation M^T; exact integer powers, including inverse.
  for L in (1,3,7):
   powers={j:np.rint(np.linalg.matrix_power(M.astype(float),j).T).astype(np.int64) for j in range(-L,L+1)}
   rows=[];cols=[];vals=[];edges={}
   for i,k in enumerate(K):
    for j in range(-L,L+1):
     v=idx.get(tuple(powers[j]@k))
     if v is not None:
      val=np.sqrt(w[i]*w[v])*(1-abs(j)/(L+1))
      rows.append(i);cols.append(v);vals.append(val)
      edges[(i,j)]=v
   D=sparse.csr_matrix((vals,(rows,cols)),shape=(len(K),len(K)))
   if np.max(abs((D-D.T).data),initial=0)>1e-12:raise RuntimeError('symmetry')
   for p in (1,2,3):
    brute=D
    for _ in range(p-1):brute=brute@D
    actual=float(brute.diagonal().sum())
    # Closed-time path coefficient, independent expansion.
    pred=0.
    for js0 in itertools.product(range(-L,L+1),repeat=p-1):
     js=(*js0,-sum(js0))
     if abs(js[-1])>L:continue
     c=np.prod([1-abs(j)/(L+1) for j in js])
     if c==0:continue
     for i in range(len(K)):
      v=i;wt=w[i]
      for j in js[:-1]:
       v=edges.get((v,j),-1)
       if v<0:break
       wt*=w[v]
      if v>=0 and edges.get((v,js[-1]),-1)==i:pred+=c*wt
    err=abs(actual-pred)/max(1.,actual)
    if err>1e-10:raise RuntimeError(('word',d,R,L,p,err))
    maxerr['trace']=max(maxerr['trace'],err);counts['exact_word_path']+=1
    if L==7 and p==2:illustrations[f'd{d}_R{R}_m2']=float(actual/R**d)
   # sampled arbitrary principal finite fibers must be PSD (including when multiple edge labels coincide).
   for i in rng.integers(0,len(K),size=10):
    ids=set([int(i)]);ids.update(edges[(int(i),j)] for j in range(-L,L+1) if (int(i),j) in edges)
    a=D[np.ix_(sorted(ids),sorted(ids))].toarray()
    err=max(0.,-np.linalg.eigvalsh(a)[0]);maxerr['neg']=max(maxerr['neg'],float(err))
    if err>1e-10:raise RuntimeError('PSD')
    counts['positivity']+=1
  # Exact hyperbolic forward/backward visits in bounded annulus.
  for k in K[rng.integers(0,len(K),size=20)]:
   visits=0
   for t in range(-12,13):
    xi=np.linalg.matrix_power(M.astype(float),t).T@k/R
    if .22<np.linalg.norm(xi)<1:visits+=1
   if visits>12:raise RuntimeError('annular visit')
   counts['annular_visit']+=1
for n in (4,13,51):
 for _ in range(10):
  w=rng.random(n);w[rng.random(n)<.3]=0;v=np.sqrt(w);s=w.sum()
  if not s:continue
  i=np.arange(n);D=np.outer(v,v)
  for L in (n,10*n,100*n):
   B=D*np.maximum(0,1-abs(i[:,None]-i)/(L+1))
   err=np.linalg.norm(B-D,'fro')/s
   if err>n/(L+1)+1e-12:raise RuntimeError('rank-one')
   maxerr['rank_one']=max(maxerr['rank_one'],float(err));counts['rank_one']+=1
print(json.dumps({'counts':counts,'max_error':maxerr,'illustrative_discrete_moment':illustrations},sort_keys=True))
