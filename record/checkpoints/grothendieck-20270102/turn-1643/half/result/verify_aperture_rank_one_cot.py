import numpy as np,json
rng=np.random.default_rng(20270102)
counts=dict(secular=0,interlacing=0,variance=0,cauchy=0)
err=dict(secular=0.,variance=0.,cauchy=0.)
for N in (3,7,12,25):
 for _ in range(6):
    th=np.sort(rng.uniform(-np.pi,np.pi,N));w=rng.random(N);w/=sum(w)
    U=np.diag(np.exp(1j*th));v=np.sqrt(w)
    for ph in (.1,.8,2.4,-1.7):
      W=(np.eye(N)+(np.exp(1j*ph)-1)*np.outer(v,v))@U
      eig=np.angle(np.linalg.eigvals(W))
      def F(x):return np.sum(w/np.tan((x-th)/2))
      for x in eig:
        e=abs(F(x)-1/np.tan(ph/2))
        err['secular']=max(err['secular'],e);counts['secular']+=1
        if e>1e-5:raise ValueError(('secular',e))
      for i in range(N):
        a,b=th[i],(th[(i+1)%N] if i+1<N else th[0]+2*np.pi)
        n=sum(a<e<b or a<e+2*np.pi<b for e in eig)
        if n!=1:raise ValueError('interlacing')
        counts['interlacing']+=1
    # positive weighted Cot field histogram vs Cauchy quantiles, numerical only.
    x=np.arange(4096, dtype=float)*2*np.pi/4096-np.pi+.00013
    f=np.sum(w[:,None]/np.tan((x[None,:]-th[:,None])/2),axis=0)
    for z in (-3,-1,0,1,3):
      e=abs(np.mean(f<=z)-(.5+np.arctan(z)/np.pi))
      err['cauchy']=max(err['cauchy'],e);counts['cauchy']+=1
      if e>.02:raise ValueError(('cauchy',e))
# random sphere variance of arbitrary Hermitian diagonal K, with Monte Carlo tolerance
for r in (3,7,13):
 k=rng.normal(size=r);g=rng.normal(size=(50000,r))+1j*rng.normal(size=(50000,r));g/=np.linalg.norm(g,axis=1)[:,None]
 v=np.sum(abs(g)**2*k[None,:],axis=1)
 exact=(np.sum(k*k)-sum(k)**2/r)/(r*(r+1))
 e=abs(np.var(v)-exact)/exact;err['variance']=max(err['variance'],e);counts['variance']+=1
 if e>.04:raise ValueError(('variance',e))
print(json.dumps(dict(counts=counts,max_errors={k:format(v,'.9e') for k,v in err.items()}),sort_keys=True))
