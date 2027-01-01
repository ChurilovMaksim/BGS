"""Finite rank-phase/trace-log and positive-ratio density pin controls only."""
if not __debug__:
    raise RuntimeError("refuse optimized mode; assertions required")
import json
from pathlib import Path
import numpy as np
rng=np.random.default_rng(20270101)

def random_unitary(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(z)
    return q*(np.diag(r)/np.abs(np.diag(r))).conj()

def turns(u): return np.mod(np.angle(np.linalg.eigvals(u))/(2*np.pi),1)

def bernoulli(t):
    t=np.mod(t,1.)
    return np.pi**2*(t*t-t+1/6)

def logdist2(x,y):
    return np.sum(bernoulli(x[:,None]-x))+np.sum(bernoulli(y[:,None]-y))-2*np.sum(bernoulli(x[:,None]-y))

def transform(v,phase): return np.eye(len(v))+(np.exp(1j*phase)-1)*np.outer(v,v.conj())

def ewidth(x,a):
    n=len(x); r=np.exp(-a/n)
    return -np.log(np.abs(1-r*np.exp(2j*np.pi*(x[:,None]-x)))).sum()/n

max_exact=0; max_rank=0; max_abel=0; max_motion=0; count_exact=0; count_r=0
for n in [2,3,5,8,11,15]:
    for i in range(32):
        if i%4==0:
            # Deliberately repeated spectrum and possible noncyclic v.
            q=random_unitary(n); x0=np.round(rng.random(n)*3)/3
            u=q@np.diag(np.exp(2j*np.pi*x0))@q.conj().T
            v=q[:,i%n] if i%8==0 else random_unitary(n)[:,0]
        else:
            u=random_unitary(n); v=random_unitary(n)[:,0]
        ph=float(rng.uniform(.0001,2*np.pi-.0001)); w=transform(v,ph)@u
        x=turns(u); y=turns(w)
        err=abs(logdist2(x,y)-ph*(2*np.pi-ph)/2)
        max_exact=max(max_exact,err); count_exact+=1
        assert err<1e-10,(n,i,err)
        if i%4:
            # Generic simple, cyclic case: unique right-gap matching.
            xx=np.sort(x); yy=np.sort(y); yext=np.r_[yy,yy+1]
            moved=0.
            for j in range(n):
                yj=yext[np.searchsorted(yext,xx[j],side='right')]; moved+=yj-xx[j]
                assert yj <= (xx[j+1] if j<n-1 else xx[0]+1)+1e-10
            err=abs(moved-ph/(2*np.pi)); max_motion=max(max_motion,err)
            assert err<1e-10
        q=random_unitary(n); rnk=int(rng.integers(1,n+1)); phases=rng.uniform(0,2*np.pi,rnk)
        scale=q@np.diag(np.r_[np.exp(1j*phases),np.ones(n-rnk)])@q.conj().T
        y=turns(scale@u)
        cap=np.sqrt(phases*(2*np.pi-phases)/2).sum()
        d=np.sqrt(max(0.,logdist2(x,y)))
        err=max(0.,d-cap); max_rank=max(max_rank,err); count_r+=1
        assert err<1e-10
        for a in [.05,.4,1.3,5.,15.]:
            diff=abs(np.sqrt(max(0.,ewidth(x,a)))-np.sqrt(max(0.,ewidth(y,a))))
            err=max(0.,diff-cap/np.sqrt(np.e*a)); max_abel=max(max_abel,err)
            assert err<1e-10
# Additional check of scalar same-radii density pin. Random distributions with exact mean <=1.
count_j=0; min_gap=1.
for i in range(1000):
    a=float(rng.uniform(.01,2)); b=a+float(rng.uniform(.05,3));
    x=rng.lognormal(0,1.1,10); w=rng.dirichlet(np.ones(10)); x*=rng.uniform(.01,1)/(w@x)
    Z=lambda d:(b*b*np.exp(-2*a*d)-a*a*np.exp(-2*b*d))/(b*b-a*a)
    gap=float(w@Z(x)-Z(1.)); min_gap=min(min_gap,gap)
    assert gap>0; count_j+=1
out=dict(status='PASS', rank_one_cases=count_exact, rank_cases=count_r, abel_cases=5*count_r,
         max_exact_phase_metric_error=max_exact,max_oriented_motion_error=max_motion,
         max_rank_bound_violation=max_rank,max_abel_bound_violation=max_abel,jensen_cases=count_j,
         min_positive_jensen_gap=min_gap,scope='finite identities and inequalities only; not native rank-one stationarity or energy')
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(out)
