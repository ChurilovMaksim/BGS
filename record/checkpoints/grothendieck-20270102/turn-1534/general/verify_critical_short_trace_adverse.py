import numpy as np, json
cases=0
for K,M,d in [(101,8,7),(151,9,13),(401,4,9),(503,3,11)]:
    N=K*M
    rng=np.random.default_rng(K)
    base=np.array([(th+2*np.pi*k)/K for th in rng.uniform(0,2*np.pi,M) for k in range(K)])
    for a in (.01,.05,.1):
        new=base+(a/d)*np.sin(d*base)
        p=lambda m: np.sum(np.exp(1j*m*new))
        if abs(p(d)+a*N/2)>N*a*a/2+1e-8: raise RuntimeError('critical Taylor')
        if max(abs(p(m)) for m in range(1,d))>1e-8: raise RuntimeError('prefix')
        cases+=1
print(json.dumps({'critical_prefix':cases}))
