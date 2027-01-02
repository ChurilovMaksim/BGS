import numpy as np,math,json
rng=np.random.default_rng(20270102+1853)
def partitions(n):
 if n==0:
  yield ()
  return
 for p in partitions(n-1):
  for j in range(max(p,default=-1)+2):
   yield (*p,j)
def graph_moment(k,lam,marks,prob):
 # g(y)=exp(-y²/2), illustrative Schwartz-positive g; closed Gaussian integrals.
 # Root size-biased μ: τ_l=E_μ t^(l−1).
 ans=0.;terms=0
 for p in partitions(k):
  r=max(p)+1;L=np.zeros((r,r))
  for j in range(k):
   u=p[j];v=p[(j+1)%k]
   if u!=v:
    L[u,u]+=1;L[v,v]+=1;L[u,v]-=1;L[v,u]-=1
  det=1. if r==1 else np.linalg.det(L[1:,1:])
  sizes=np.bincount(p)
  w=np.prod([np.sum(prob*marks**(size-1+(i==0))) if i==0 else np.sum(prob*marks**(size-1)) for i,size in enumerate(sizes)])
  # root has one extra endpoint, μ gives t^size; other blocks ν gives μ t^(size−1).
  if r>1 and det<=0:raise RuntimeError('connected graph')
  value=(lam/np.sqrt(2*np.pi))**k*(np.sqrt(2*np.pi)/lam)**(r-1)/np.sqrt(det)*w
  ans+=value;terms+=1
 return ans,terms
counts={'hard_low_moments':0,'partition_integrals':0,'marked_bias':0,'finite_gram_positive':0}
errors={'hard':0.,'bias':0.,'PSD':0.,'illustrative_MC':0.};illustr={}
# analytic low moment cross check
for lam in (.3,.7,1.,2.,4.):
 kap=lambda j:lam/np.sqrt(2*np.pi*j)
 for k,ref in [(1,kap(1)),(2,kap(1)**2+kap(2)),(3,kap(1)**3+3*kap(1)*kap(2)+kap(3)),(4,kap(1)**4+6*kap(1)**2*kap(2)+2*kap(2)**2+4*kap(1)*kap(3)+kap(4)+(lam/np.sqrt(2*np.pi))**4*np.sqrt(np.pi/2)/lam)]:
  av,n=graph_moment(k,lam,np.array([1.]),np.array([1.]))
  er=abs(av-ref);errors['hard']=max(errors['hard'],er);counts['hard_low_moments']+=1
  if er>1e-10:raise RuntimeError('hard moment')
for marks,prob in [(np.array([.25,.75]),np.array([.4,.6])),(np.array([.1,.4,1.]),np.array([.2,.3,.5])),(np.array([1.]),np.array([1.]))]:
 intensity=prob/marks
 for k in range(1,9):
  root_seen=np.sum(prob*marks**(k-1));other=np.sum(intensity*marks**k)
  er=abs(root_seen-other)
  if er>1e-12:raise RuntimeError('Palm bias')
  errors['bias']=max(errors['bias'],float(er));counts['marked_bias']+=1
 for lam in (.5,1.5):
  for k in range(1,7):
   av,n=graph_moment(k,lam,marks,prob);counts['partition_integrals']+=n
   if av<0 or not np.isfinite(av):raise RuntimeError('mark graph')
  # stochastic finite window illustration with explicitly finite truncated Palm process
  R=12/lam;reps=1800;mean=np.zeros(4)
  for rep in range(reps):
   count=rng.poisson(2*R*intensity.sum());xx=np.concatenate(([0.],rng.uniform(-R,R,count)))
   tt=np.concatenate(([rng.choice(marks,p=prob)],rng.choice(marks,size=count,p=intensity/intensity.sum())))
   K=lam/np.sqrt(2*np.pi)*np.sqrt(tt[:,None]*tt[None,:])*np.exp(-.5*(lam*(xx[:,None]-xx[None,:]))**2)
   if rep<12:
    neg=max(0.,-np.linalg.eigvalsh(K)[0]);errors['PSD']=max(errors['PSD'],float(neg));counts['finite_gram_positive']+=1
    if neg>1e-9:raise RuntimeError('positive kernel')
   v=np.zeros(len(K));v[0]=1.
   for p in range(4):v=K@v;mean[p]+=v[0]/reps
  ref=np.array([graph_moment(k,lam,marks,prob)[0] for k in range(1,5)])
  rel=np.max(abs(mean-ref)/np.maximum(ref,1e-10));errors['illustrative_MC']=max(errors['illustrative_MC'],float(rel))
  # this check is illustrative Monte Carlo, not a proof of infinite-volume law
  if rel>.3:raise RuntimeError(('illustrative MC',lam,marks.tolist(),mean,ref))
  illustr[f'lambda={lam},marks={marks.tolist()}']={'MC':mean.tolist(),'analytic':ref.tolist()}
print(json.dumps({'counts':counts,'max_error':errors,'finite_window_illustrative_MC':illustr},sort_keys=True))
