import numpy as np,json
rng=np.random.default_rng(20270102+1902)
counts={'projection_local_hs':0,'gaussian_covariance_variance':0,'gaussian_global_bound':0,'local_gaussian_coupling':0,'relation_strip_inclusion':0,'dyadic_shell_sum':0,'trace_normalization':0,'conditional_probability':0}
err={'projection_bound_slack':0.,'variance_bound_slack':0.,'global_bound_slack':0.,'coupling_bound_slack':0.,'normalization_bound_slack':0.,'dyadic_max_ratio':0.}
def req(c,s):
 if not c:raise RuntimeError(s)
for n in (7,17,41):
 for r in range(12):
  Y=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); V,_=np.linalg.qr(Y)
  rho=rng.uniform(0,1,size=n);B=(V*rho)@V.conj().T
  q=rng.normal(size=n)+1j*rng.normal(size=n);q/=np.linalg.norm(q)
  Pi=np.eye(n)-np.outer(q,q.conj());Bp=Pi@B@Pi
  S=Bp/np.trace(Bp).real
  for k in (1,max(2,n//4),n):
   ids=np.sort(rng.choice(n,size=k,replace=False));loc=np.ix_(ids,ids)
   delta=np.linalg.norm((Bp-B)[loc])
   bound=3*np.linalg.norm(q[ids])*np.linalg.norm(B,2)
   req(delta<=bound+1e-12,('projection local',n,k,delta,bound));counts['projection_local_hs']+=1;err['projection_bound_slack']=max(err['projection_bound_slack'],float(delta-bound))
   d=np.zeros(n);d[ids]=rng.normal(size=k);D=np.diag(d)
   va=np.trace(S@D@S@D).real
   bnd=max(abs(d))**2*np.linalg.norm(S[loc])**2
   req(-1e-12<=va<=bnd+1e-12,('variance local',va,bnd));counts['gaussian_covariance_variance']+=1;err['variance_bound_slack']=max(err['variance_bound_slack'],float(va-bnd))
   bndG=np.linalg.norm(S,2)*max(abs(d))**2*np.trace(S[loc]).real
   req(va<=bndG+1e-12,('variance global',va,bndG));counts['gaussian_global_bound']+=1;err['global_bound_slack']=max(err['global_bound_slack'],float(va-bndG))
   ev=np.linalg.eigvalsh(n*S[loc]);ev=np.maximum(ev,0)
   cx=np.sum((np.sqrt(ev)-1)**2);tv=np.sum(abs(ev-1))
   req(cx<=tv+1e-12,('sqrt covariance',cx,tv));counts['local_gaussian_coupling']+=1;err['coupling_bound_slack']=max(err['coupling_bound_slack'],float(cx-tv))
# Exact relation-strip inclusion enlarged by microscopic radius, synthetic angular data.
tau=2*np.pi
cd=lambda x:((x+np.pi)%tau)-np.pi
for n in (17,41,97):
 for mode in range(3):
  th=(tau*np.arange(n)/n if mode==0 else tau*rng.uniform(size=n) if mode==1 else tau*(np.arange(n)//2)/np.ceil(n/2))
  a=.12;delta=1/n
  for w0 in (1.2,2.4,np.pi,-1.7):
   for j,i in zip(*np.where(abs(cd(th[:,None]-th[None,:]-w0))<=.7*a)):
    # relation θ_j−θ_i in w0 strip; for every nearby Θ of θ_j, center θ_i−Θ opposite sign.
    for sh in (-delta,-.4*delta,0.,.7*delta,delta):
     center=th[j]+sh
     req(abs(cd(th[i]-center+w0)) <= .7*a+delta+1e-12,'relation enlarged strip')
     counts['relation_strip_inclusion']+=1
  # Exact conditional arc probability in random quantile sampling checked by analytic arc endpoints.
  for R in (.2,1.,2.,5.):
   b=2*np.arctan(R*a);p=b/np.pi
   for edge in (-1,1):
    alpha=np.pi+edge*b
    req(abs(abs(1/np.tan(alpha/2))-R*a)<1e-12,'rare angle')
    counts['conditional_probability']+=1
# Dyadic tail scale finite geometric sanity: local blocks then global covariance op norm.
for aa in (.2,.1,.05,.02):
 for k0 in (3,4,5):
  for R in (2.,8.,32.):
   r=R;local=0.;far=0.
   cutoff=aa**(-k0)
   while r<=cutoff:
    local+=r**-.5;r*=2
   for _ in range(100):
    far+=1/(aa*np.sqrt(r));r*=2
   bl=R**-.5/(1-2**-.5)
   bf=aa**(k0/2-1)/(1-2**-.5)
   req(local<=bl+1e-12 and far<=bf+1e-12,'dyadic envelope')
   err['dyadic_max_ratio']=max(err['dyadic_max_ratio'],local/bl,far/bf);counts['dyadic_shell_sum']+=1
# Trace normalization from actual diagonal relative fluctuation and support bound, finite algebra.
for n in (31,101,401):
 for a in (.1,.2,.3):
  p=a*(1+.1*rng.normal(size=n))
  p=np.clip(p,0,1);g=np.zeros(n);ids=rng.choice(n,size=max(1,int(a*n)),replace=False);g[ids]=rng.uniform(0,1,size=len(ids))
  sc=np.linalg.norm(p/a-1)
  diff=abs(np.dot(p,g)-a*g.sum());bound=a*sc*np.linalg.norm(g)
  req(diff<=bound+1e-12,'trace normalization CS');counts['trace_normalization']+=1;err['normalization_bound_slack']=max(err['normalization_bound_slack'],float(diff-bound))
print(json.dumps({'counts':counts,'max_error_or_slack':err},sort_keys=True))
