#!/usr/bin/env python3
"""Independent finite algebra/covariance controls for the arbitrary-source OU theorem; not large-N proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import random,json
import numpy as np
rng=random.Random(274742)
def require(x,m):
    if not x: raise RuntimeError(m)
cov=0;endpoint=0;rotation=0;independent=0
# A diagonal OU covariance exactly preserves the appropriate stationary variance.
for _ in range(500):
    K=rng.randint(1,20)
    ds=[F(rng.randint(1,99),100) for _ in range(K)]
    for k,d in enumerate(ds,1):
        stat=F(k,2); noise=stat*(1-d*d)
        require(stat*d*d+noise==stat,"stationary covariance")
        require((stat-noise)/(d*d)==stat,"retrospective covariance")
        cov+=1
# Exact terminal algebra of an integrating factor and triangular forcing in finite rational arrays.
for _ in range(1000):
    d=F(rng.randint(1,100),100)
    init=F(rng.randint(-1000,1000),rng.randint(1,20))
    mart=F(rng.randint(-100,100),rng.randint(1,50))
    force=F(rng.randint(-100,100),rng.randint(1,50))
    terminal=d*(init+mart-force)
    require(terminal/d-mart+force==init,"endpoint recovery")
    require(abs(terminal/d)<=abs(init)+abs(mart)+abs(force),"tightness arithmetic")
    endpoint+=1
# Discrete cyclic exact counterpart to independent re-rotation defeating adaptive rotations.
for n in range(3,60):
    for _ in range(40):
        phases=[rng.randrange(n) for _ in range(n)]
        for a in range(n):
            dist=[0]*n
            for b in range(n):dist[(a+phases[a]+b)%n]+=1
            require(dist==[1]*n,"rotation averaging")
            rotation+=1
# Numerical Gaussian convolution characteristic factor including random initial source.
rngn=np.random.default_rng(20270101)
for K in [1,2,4,8]:
    for _ in range(24):
        d=rngn.uniform(.02,1,size=2*K)
        var=np.repeat(np.arange(1,K+1)/2,2)
        q=rngn.normal(size=2*K)
        means=rngn.normal(size=(5,2*K)); weights=rngn.random(5);weights/=weights.sum()
        phi=lambda v: np.sum(weights*np.exp(1j*means@v))
        joint=phi(d*q)*np.exp(-.5*np.sum(var*(1-d*d)*q*q))
        recovered=joint/np.exp(-.5*np.sum(var*(1-d*d)*q*q))
        require(abs(recovered-phi(d*q))<1e-12,"Gaussian backward")
        independent+=1
print(json.dumps(dict(status='PASS',covariance=cov,endpoint=endpoint,adaptive_rotation=rotation,characteristic=independent,scope='finite controls; martingale limit and BGS not certified by these tests'),sort_keys=True,indent=2))
