"""Finite charge characteristic and common-origin count coupling controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import itertools
import json
import numpy as np


def require(cond,msg):
    if not cond:
        raise RuntimeError(msg)


rng=np.random.default_rng(20261228)
checks=dict(path_charge=0, ensemble_trace=0, centered_multipliers=0, count_coupling=0)
worst=dict(ensemble_trace_error=0., centered_bound_excess=0., large_charge_excess=0.,
           count_coupling_excess=0.)
n=3
labels=list(itertools.permutations(range(n),2))
R=len(labels)
X=rng.normal(size=(R,R))+1j*rng.normal(size=(R,R))
S,_=np.linalg.qr(X)
nodes,weights=np.polynomial.legendre.leggauss(9)
weights=weights/2
for eps in (0.08,0.22,0.5):
    for m in (1,2,3,4):
        path_average=0j
        for word in itertools.product(range(R),repeat=m):
            b=np.zeros(n,dtype=int)
            coeff=1+0j
            for t,p in enumerate(word):
                i,j=labels[p]
                b[i]+=1
                b[j]-=1
                coeff*=S[word[(t+1)%m],p]
            require(b.sum()==0 and np.abs(b).sum()<=2*m,"exact static charge")
            factor=np.prod(np.sinc(eps*b/np.pi))
            path_average+=coeff*factor
            checks["path_charge"]+=1
        quad=0j
        for ix in itertools.product(range(len(nodes)),repeat=n):
            d=eps*nodes[list(ix)]
            om=np.exp(1j*np.array([d[i]-d[j] for i,j in labels]))
            V=om[:,None]*S
            quad+=np.prod(weights[list(ix)])*np.trace(np.linalg.matrix_power(V,m))
        e=abs(quad-path_average)
        worst["ensemble_trace_error"]=max(worst["ensemble_trace_error"],float(e))
        require(e<3e-11,"phase ensemble trace identity")
        checks["ensemble_trace"]+=1

for _ in range(1200):
    m=int(rng.integers(1,100))
    b=np.zeros(10,dtype=int)
    for i,j in rng.integers(0,10,size=(m,2)):
        b[i]+=1
        b[j]-=1
    eps=float(rng.uniform(0,0.7))
    scales=eps*rng.random(10)
    # Independent centered Rademacher variables of different amplitudes.
    f=np.prod(np.cos(scales*b))
    bd=0.5*eps**2*np.sum(b*b)
    excess=abs(1-f)-bd
    worst["centered_bound_excess"]=max(worst["centered_bound_excess"],float(excess))
    require(excess<2e-12,"centered characteristic bound")
    hm=np.max(np.abs(b))
    fu=np.prod(np.sinc(eps*b/np.pi))
    lim=min(1.,1/(eps*hm)) if eps*hm>0 else 1.
    worst["large_charge_excess"]=max(worst["large_charge_excess"],float(abs(fu)-lim))
    require(abs(fu)<=lim+2e-12,"large charge filter bound")
    checks["centered_multipliers"]+=1

# Numerical uniform-origin coupling; arbitrary finite list of intervals.
for n in (5,11,23):
    pos=rng.uniform(0,n,n)
    for k in (1,3,7):
        shifts=rng.uniform(-0.2,0.2,n)
        origin=np.linspace(0,n,50001,endpoint=False)
        old=(pos[:,None]-origin[None,:]+n/2)%n-n/2
        new=(pos[:,None]+shifts[:,None]-origin[None,:]+n/2)%n-n/2
        bad=np.zeros(len(origin),bool)
        for _ in range(k):
            l=float(rng.uniform(-n/4,n/4))
            r=l+float(rng.uniform(0.1,0.8))
            bad|=((old>=l)&(old<r)).sum(axis=0)!=((new>=l)&(new<r)).sum(axis=0)
        rhs=min(1.,2*k*np.mean(np.abs(shifts)))
        excess=float(np.mean(bad)-rhs)
        worst["count_coupling_excess"]=max(worst["count_coupling_excess"],excess)
        require(excess<2e-4,"count vector union coupling")
        checks["count_coupling"]+=1
print(json.dumps({"checks":checks,"worst":worst,"status":"PASS"},sort_keys=True))
