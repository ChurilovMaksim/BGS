"""Finite exact stop-loss and spread checks, not a proof of ODE asymptotics."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import random, math
import numpy as np
from scipy.integrate import solve_ivp
rng=random.Random(31052026)
counts=dict(exact_stop_loss=0, convex_reconstruction=0, shift_drift=0,
            chronological_counts=0, block_spread=0, adverse=0)
# Rational lattice exact Lebesgue integral: all boundaries on denominator grid.
for n in range(1,21):
    D=11
    for _ in range(36):
        y=sorted(rng.randrange(n*D) for j in range(n))
        # duplicates deliberately frequent
        L=rng.randrange(1,n*D)
        # origin (j+1/2)/D, no endpoints; all distances doubled
        obs=[sum(0<=((2*x-(2*j+1))%(2*n*D))<2*L for x in y) for j in range(n*D)]
        assert Q(sum(obs),n*D)==Q(L,D)
        for k in range(n+1):
            empirical=Q(sum(max(0,c-k) for c in obs),n*D)
            if k<n:
                geom=Q(sum(max(0,L-((y[(i+k)%n]+((i+k)//n)*n*D)-y[i])) for i in range(n)),n*D)
            else:geom=0
            assert empirical==geom
            counts["exact_stop_loss"]+=1
        psi=[rng.randrange(-9,10)]
        inc=rng.randrange(-7,8)
        for j in range(n):
            psi.append(psi[-1]+inc);inc+=rng.randrange(0,8)
        for m in range(n+1):
            expr=psi[0]+(psi[1]-psi[0])*m+sum((psi[j+1]-2*psi[j]+psi[j-1])*max(0,m-j) for j in range(1,n))
            assert expr==psi[m]; counts["convex_reconstruction"]+=1

def kfun(n,u):
    return math.pi/n/math.tan(math.pi*u/n)
def drift(x):
    n=len(x);d=x[:,None]-x[None,:]
    np.fill_diagonal(d,n/2)
    a=np.pi/n/np.tan(np.pi*d/n);np.fill_diagonal(a,0)
    return np.sum(a,axis=1)
def chord(y,k):
    n=len(y);return np.r_[y[k:],y[:k]+n]-y
def loss(y,L,k):return np.sum(np.maximum(0,L-chord(y,k)))/len(y)
nrng=np.random.default_rng(20261231)
worst_increase=0.;worst_block=0.
for n in (2,3,5,7,9,13,23):
    for _ in range(40):
        y=np.sort(nrng.uniform(0,n,n));dy=drift(y)
        for k in range(1,n):
            d=chord(y,k)
            dd=np.r_[dy[k:],dy[:k]]-dy
            for p in (1,3,5):
                gp=((d-k)/n)**p
                assert float(gp@dd)<1e-8*(1+np.sum(abs(gp*dd)))
                counts["shift_drift"]+=1
        for r in range(1,n+1):
            for i in [0,n//2,n-1]:
                ind=[(i+j)%n for j in range(r)]
                Y=np.array([y[(i+j)%n]+((i+j)//n)*n for j in range(r)])
                rhs=2*((Y-Y.mean())@dy[ind])
                worst_block=max(worst_block,rhs-r*(r-1))
                assert rhs<=r*(r-1)+1e-7
                counts["block_spread"]+=1
    for _ in range(10):
        gaps=nrng.lognormal(0,.8,n); y=np.r_[0,np.cumsum(gaps[:-1])]*n/gaps.sum()
        sol=solve_ivp(lambda s,x:drift(x),(0,.3),y,method="DOP853",rtol=2e-11,atol=1e-12,t_eval=[0,.03,.1,.3])
        assert sol.success
        for k in range(1,n):
            for L in (.2,.5,1.0,1.7,n*.93):
                if L>=n:continue
                a=[loss(Y,L,k) for Y in sol.y.T]
                inc=max(np.diff(a));worst_increase=max(worst_increase,inc)
                assert inc<=3e-9
                counts["chronological_counts"]+=1
# Nonconsecutive block need not have nonpositive exterior covariance.
for gap in [1e-2,1e-3,1e-4]:
    y=np.array([0.,gap,1.])
    ind=[0,2];Y=y[ind]
    sp=2*(Y-Y.mean())@drift(y)[ind]
    assert sp>2;counts["adverse"]+=1
print({"PASS":counts,"max_chronological_positive_error":worst_increase,
       "max_block_excess":worst_block})
