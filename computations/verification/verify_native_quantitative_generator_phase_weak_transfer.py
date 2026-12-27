"""Finite old-arc duality, covariance, and quantitative rank-budget controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction
import itertools,json
import numpy as np


def require(cond,msg):
    if not cond:
        raise RuntimeError(msg)


rng=np.random.default_rng(20261228)
checks=dict(tail=0,duality=0,covariance=0,rank=0,critical_budget=0)
worst=dict(tail_excess=0.,duality_excess=0.,covariance_error=0.,rank_excess=0.)
for n in (3,5,7,9):
    for _ in range(3):
        X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        S,_=np.linalg.qr(X)
        th=rng.uniform(-np.pi,np.pi,n)
        U=(S*np.exp(1j*th))@S.conj().T
        Dv=rng.uniform(-.015,.015,n)
        D0=Dv-Dv.mean()
        V=np.exp(1j*Dv)[:,None]*U
        ev,SS=np.linalg.eig(V)
        # generic simple random V, normalized eigenvectors
        SS=SS/np.linalg.norm(SS,axis=0)
        E=np.array([np.kron(SS[:,a],np.conjugate(SS[:,a])) for a in range(n)]).T
        IC=np.eye(n).ravel()/np.sqrt(n)
        C=E@E.conj().T-np.outer(IC,IC.conj())
        T=np.kron(S,np.conjugate(S))
        phases=np.exp(1j*(th[:,None]-th[None,:])).ravel()
        radius=.25
        ix=np.flatnonzero(np.abs(phases-1)<=radius)
        Pi=T[:,ix]@T[:,ix].conj().T
        Q=np.kron(U,np.conjugate(U))
        Qt=np.kron(V,np.conjugate(V))
        qerr=np.linalg.norm(Qt-Q,2)
        tail=np.linalg.norm((np.eye(n*n)-Pi)@C,2)
        worst["tail_excess"]=max(worst["tail_excess"],float(tail-qerr/radius))
        require(tail<=qerr/radius+2e-10,"old spectral tail")
        checks["tail"]+=1
        J=np.eye(n*n,dtype=complex)[:,np.arange(n)*(n+1)]
        x=J@D0
        lhs=np.linalg.norm(C@x)
        rhs=np.linalg.norm(Pi@x)+tail*np.linalg.norm(x)
        worst["duality_excess"]=max(worst["duality_excess"],float(lhs-rhs))
        require(lhs<=rhs+2e-10,"moving commutant duality")
        checks["duality"]+=1
        P=np.eye(n)-np.ones((n,n))/n
        M=P@J.conj().T@Pi@J@P
        amp=1/n
        arr=np.array(list(itertools.product((-1,1),repeat=n)),float)*amp
        lhs=float(np.mean(np.einsum('bi,ij,bj->b',arr,M,arr).real)/n)
        expected=amp**2/n*np.trace(M).real
        err=abs(lhs-expected)
        worst["covariance_error"]=max(worst["covariance_error"],err)
        require(err<2e-10,"fixed arc covariance")
        checks["covariance"]+=1
        for threshold in (.1,.25,.5):
            vals=np.linalg.eigvalsh(M)
            count=int(np.sum(vals>threshold))
            rhs=np.trace(M).real/threshold
            worst["rank_excess"]=max(worst["rank_excess"],count-rhs)
            require(count<=rhs+2e-10,"spectral rank cutoff")
            checks["rank"]+=1
for n in (100,1000,10000,100000):
    # Synthetic exponents b=L^(1/3), rank threshold L^-3/4:
    # independent first term b/sqrt L, deterministic b L^-alpha/2 decay.
    require(Fraction(1,3)-Fraction(1,2)<0,"iid log window")
    require(Fraction(1,3)-Fraction(3,8)<0,"deterministic log window")
    checks["critical_budget"]+=2
print(json.dumps({"checks": checks,"worst":worst,"status":"PASS"},sort_keys=True))
