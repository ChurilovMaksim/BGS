import itertools, json, math
import numpy as np
from scipy.optimize import minimize

def need(condition):
    if not condition: raise RuntimeError('failed')

def overload(n,r):
    N=len(n); a=np.ones(N)
    for i in range(N):
        s=0
        for l in range(1,N):
            s+=n[(i+l-1)%N]
            for k in range(l): a[(i+k)%N]=max(a[(i+k)%N],(s-r)/l)
    return a
rng=np.random.default_rng(42); counts={'continuous':0,'integer':0,'adverse':0,'maximal':0}
for N in range(2,15):
    for _ in range(50):
        n=rng.multinomial(N,rng.dirichlet(np.ones(N)*0.3)); r=int(rng.integers(1,N+1)); a=overload(n,r)
        yy=lambda d:n+np.roll(d,1)-d
        obj=lambda d:np.sum(yy(d)**2)
        jac=lambda d:2*(np.roll(yy(d),-1)-yy(d))
        sol=minimize(obj,np.zeros(N),jac=jac,bounds=[(0,r)]*N,method='L-BFGS-B',options={'ftol':1e-14,'gtol':1e-9,'maxiter':2000})
        y=yy(sol.x); need(np.min(y)>=-1e-5 and np.max(y-a)<1e-5); counts['continuous']+=1
        D=np.floor(np.clip(sol.x,0,r)+1e-9).astype(int); Y=yy(D); need(np.min(Y)>=0 and np.max(Y-a)<=1+1e-8 and np.sum(Y)==N); counts['integer']+=1
        K=int(rng.integers(1,5)); y0=np.maximum(0,Y-K); maximal=overload(y0,0)
        # for maximal include 1 baseline, which is not admissible for zero tail; compute exact separately
        mx=np.zeros(N)
        for i in range(N):
            for l in range(1,N+1):
                js=[(i+k)%N for k in range(l)]
                mx[js]=np.maximum(mx[js],sum(y0[js])/l)
        need(np.all(np.maximum(a-K,0)<=mx+1e-9)); need(np.sum(mx**2)<=24*np.sum(y0**2)+1e-9); counts['maximal']+=1
for N in (10**6,10**8,10**10):
    for r in (int(N**.2),int(N**.5),int(N**.8)):
        M=max(2,int(min(r,N/r)**.5)); L=N//(M*M); K=2
        score=L/N*max(0,M-r/L-K)**2; need(0<=score<=1+1e-9); counts['adverse']+=1
print(json.dumps(counts,sort_keys=True))
