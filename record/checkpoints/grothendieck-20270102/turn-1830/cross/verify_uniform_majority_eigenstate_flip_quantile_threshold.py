import numpy as np,json
rng=np.random.default_rng(20270102+1824)
tau=2*np.pi
counts={'quantile':0,'threshold_log_lipschitz':0,'mixed_sign':0,'hazard_inclusion':0,'actual_interval_counts':0,'poisson_scale':0}
err={'quantile_slack':0.,'threshold_log_slack':0.,'field_relative':0.,'poisson_density':0.}
def require(c, s):
    if not c: raise RuntimeError(s)
def discrepancy(th):
    u=np.sort(th%tau)/tau
    k=np.arange(len(th))
    v0=k/len(th)-u; v1=(k+1)/len(th)-u
    return float(np.max(v1)-np.min(v0))
def gamma(f,s):return 2*np.arctan2(1.,-f/s)
def cot(t):return 1/np.tan(t/2)
def sign(x):return bool(x>0)
for n in (17,41,97,257,1021):
  for mode in ('clock','jitter','clusters','skew','duplicate'):
    if mode=='clock':th=tau*np.arange(n)/n
    elif mode=='jitter':th=(tau*np.arange(n)/n+rng.normal(scale=.5/n,size=n))%tau
    elif mode=='clusters':th=tau*(np.arange(n)//max(2,n//7))/int(np.ceil(n/max(2,n//7)))
    elif mode=='skew':th=tau*np.sort(rng.random(n)**3)
    else:th=np.zeros(n)
    d=discrepancy(th)
    for rep in range(80):
      o=rng.uniform(0,tau);a=rng.uniform(0,tau)
      al=(o-th)%tau; order=np.argsort(al,kind='stable')
      j=order[min(int(a/tau*n),n-1)]
      aj=al[j]
      qerr=abs(aj-a)-tau*d
      require(qerr<1e-12,('quantile',n,mode,qerr));counts['quantile']+=1
      err['quantile_slack']=max(err['quantile_slack'],qerr)
      ww=rng.exponential(size=n);ww/=ww.sum();w=ww[j]
      for x in (-7.5,-1.2,0.,.9,8.):
        dth=x/n; z=(aj+dth)%tau;fz=cot(z)
        fs=np.dot(ww,cot((al+dth)%tau)); aerr=tau*d+abs(dth)
        for ep in (.5,.1,1e-3,1e-12,1e-90):
          s=(1-ep)/ep; sp=s-(s+1)*w
          fh=(fs-w*fz)/(1-w)
          # Compare after division by s: avoids overflow for huge s.
          x1=((1-ep)*fz+ep*fh)*(1-w)/(1-ep)
          x2=fs/s+(sp/s)*fz
          er=abs(x1-x2)/(1+abs(x1)+abs(x2))
          require(er<5e-14,('algebra',er));err['field_relative']=max(err['field_relative'],er);counts['mixed_sign']+=1
          r=.2 if n<257 else 4*np.log(n)/(n-1)
          if w<=r and r<=.25:
            g=gamma(fs,s);gp=gamma(fs,sp)
            ge=abs(gp-g)-abs(np.log(sp/s))
            require(ge<1e-12,('threshold Lipschitz',ge));err['threshold_log_slack']=max(err['threshold_log_slack'],ge);counts['threshold_log_lipschitz']+=1
            if sign(x2)!=sign(fs/s+cot(a)):
              require(min(a,tau-a)<=aerr+1e-12 or abs(a-g)<=aerr+4*r+1e-12,('hazard',n,ep,mode))
            counts['hazard_inclusion']+=1
for n in (5,7,11,17):
  for mode in range(3): 
    th=(tau*np.arange(n)/n if mode==0 else tau*rng.random(n) if mode==1 else tau*(np.arange(n)//2)/np.ceil(n/2))
    eig=np.exp(1j*th);U=np.diag(eig)
    for rep in range(12):
      o=rng.uniform(0,tau);T=rng.random();alpha=tau*T
      al=(o-th)%tau;j=np.argsort(al,kind='stable')[min(int(T*n),n-1)]
      hstar=rng.normal(size=n)+1j*rng.normal(size=n);hstar/=np.linalg.norm(hstar)
      w=abs(hstar[j])**2;h=hstar.copy();h[j]=0;h/=np.linalg.norm(h)
      for ep in (.5,.01,1e-6):
        s=(1-ep)/ep;u=-s*cot(alpha);phase=2*np.arctan2(1.,u)
        v=np.sqrt(ep)*h;v[j]=np.sqrt(1-ep)
        R1=(np.eye(n)-2*np.outer(v,v.conj()))@U
        R2=(np.eye(n)+(np.exp(1j*phase)-1)*np.outer(hstar,hstar.conj()))@U
        e1=np.angle(np.linalg.eigvals(R1))%tau;e2=np.angle(np.linalg.eigvals(R2))%tau
        x1,x2=sorted(rng.uniform(-2,2,size=2))
        left=(o+x1/n)%tau;right=(o+x2/n)%tau;length=(right-left)%tau
        cnt=lambda aa:int(np.count_nonzero(((aa-left)%tau)<length))
        old=cnt(th%tau)
        for aa,ww,level in ((e1,abs(v)**2,0.),(e2,abs(hstar)**2,u)):
          fs1=np.dot(ww,cot((left-th)%tau));fs2=np.dot(ww,cot((right-th)%tau))
          diff=int(fs1>level)-int(fs2>level)
          require(cnt(aa)-old==diff,('interval orientation',n,mode,ep,cnt(aa)-old,diff))
          counts['actual_interval_counts']+=1
for e in (.5,.2,.01,1e-3,1e-6):
  s=(1-e)/e;q=1-2*e
  for psi in np.linspace(.001,tau-.001,45):
    p1=s/(s*s*np.sin(psi/2)**2+np.cos(psi/2)**2)
    p2=(1-q*q)/((1-q)**2+2*q*(1-np.cos(psi)))
    er=abs(p1-p2)/(1+abs(p1)+abs(p2))
    require(er<1e-8,('poisson',e,psi,er));err['poisson_density']=max(err['poisson_density'],er);counts['poisson_scale']+=1
print(json.dumps({'counts':counts,'max_error':err},sort_keys=True))
