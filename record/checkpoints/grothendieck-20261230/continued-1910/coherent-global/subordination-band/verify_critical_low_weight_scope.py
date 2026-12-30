import json, math, numpy as np
if not __debug__: raise RuntimeError('optimization disabled')
def require(c,m):
    if not c: raise RuntimeError(m)
def coeff(N,r,k,p):
    a=k*p/N
    j=np.arange(1,p+1,dtype=float)
    q=-2*r*np.sinh(a*j/N)/j
    f=np.zeros(p+1);f[0]=math.exp(-a)
    jq=j*q
    for n in range(1,p+1):f[n]=np.dot(jq[:n],f[n-1::-1])/n
    return a,abs(f[p]),abs(f[p])**2/(4*N*N*math.sinh(a/N)**2)
res={'all_repeat':0,'cluster_plus_clock':0,'min_repeat_beta_ratio':10.,'min_cluster_beta_ratio':10.,'min_repeat_heat':10.,'min_cluster_scaled_heat':10.,'union_markov_decreases':0}
for k in (.2,1.3,4.):
    c=min(.3,math.sqrt(.09/(5*k)))
    for N in (10_000,100_000,1_000_000,10_000_000):
        P=int(c*math.sqrt(N))
        for p in (max(1,P//2),max(1,3*P//4),P):
            a,b,e=coeff(N,N,k,p);require(b>=a/2,'repeat beta');require(e>=1/36,'repeat heat')
            res['all_repeat']+=1;res['min_repeat_beta_ratio']=min(res['min_repeat_beta_ratio'],b/a);res['min_repeat_heat']=min(res['min_repeat_heat'],e)
        r=int(N**.75);P=int(c*N/math.sqrt(r));M=N-r
        require(P<M,'clock base prefix exact')
        for p in (max(1,P//2),max(1,3*P//4),P):
            a,b,e=coeff(N,r,k,p);ratio=b/(a*r/N);scaled=e/(r/N)**2
            require(ratio>=.25,'cluster beta');require(scaled>=1/144,'cluster heat')
            res['cluster_plus_clock']+=1;res['min_cluster_beta_ratio']=min(res['min_cluster_beta_ratio'],ratio);res['min_cluster_scaled_heat']=min(res['min_cluster_scaled_heat'],scaled)
        if N>10_000:
            N0=N//10;r0=int(N0**.75);P0=int(c*N0/math.sqrt(r0));require(2*P*(P+1)/r**2<2*P0*(P0+1)/r0**2,'Markov decreases');res['union_markov_decreases']+=1
print(json.dumps(res,sort_keys=True))
