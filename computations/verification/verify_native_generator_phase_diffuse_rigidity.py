"""Finite degeneracy, covariance, and common-origin perturbation controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import itertools
import json
from fractions import Fraction
import numpy as np


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


rng=np.random.default_rng(20261228)
checks=dict(degenerate_velocity=0, commutant_bound=0, random_covariance=0,
            correlated_negative_control=0, local_coupling=0,
            trace_displacement=0, budget=0)
worst=dict(degenerate_velocity_error=0., commutant_excess=0.,
           covariance_error=0., local_coupling_excess=0.,
           trace_excess=0.)
tol=5e-8
for n in (3,5,7,9):
    for _ in range(3):
        X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        S,_=np.linalg.qr(X)
        # Multiple eigenvalues, with two distinct angular blocks.
        split=(n+1)//2
        theta=np.r_[np.full(split,-0.8),np.full(n-split,0.9)]
        U=(S*np.exp(1j*theta))@S.conj().T
        d=rng.uniform(-0.2,0.2,n)
        D=np.diag(d)
        d0=d-d.mean()
        true=[]
        for start,end in ((0,split),(split,n)):
            B=S[:,start:end]
            true.extend(np.linalg.eigvalsh(B.conj().T@D@B))
        true=np.asarray(true)
        h=1e-5
        for sign in (-1,1):
            Ut=np.exp(1j*sign*h*d)[:,None]*U
            angles=np.sort(np.angle(np.linalg.eigvals(Ut)))
            observed=(angles-theta)/(sign*h)
            # Negative h reverses the order within each angle block.
            for start,end in ((0,split),(split,n)):
                error=np.max(np.abs(np.sort(observed[start:end])-np.sort(true[start:end])))
                worst["degenerate_velocity_error"]=max(worst["degenerate_velocity_error"],float(error))
                require(error<4e-6,"degenerate block first-order velocities")
                checks["degenerate_velocity"]+=1

        # Exact projection on commutant at the degenerate time.
        Ct=np.zeros((n*n,n*n),complex)
        for start,end in ((0,split),(split,n)):
            B=S[:,start:end]@S[:,start:end].conj().T
            Ct+=np.kron(B,np.conjugate(B))
        # Centered generator-diagonal subspace and random exceptional projection.
        M=np.eye(n)[:,:n-1]-np.eye(n)[:,[-1]]
        Tr,_=np.linalg.qr(M)
        X=rng.normal(size=(n-1,n-1))+1j*rng.normal(size=(n-1,n-1))
        T,_=np.linalg.qr(X)
        r=max(1,(n-1)//3)
        Ediag=Tr@T[:,:r]@T[:,:r].conj().T@Tr.T
        Pdiag=Tr@Tr.T
        Hdiag=Pdiag-Ediag
        J=np.eye(n*n,dtype=complex)[:,np.arange(n)*(n+1)]
        H=J@Hdiag@J.conj().T
        E=J@Ediag@J.conj().T
        z=J@d0
        eta=np.linalg.norm(Ct@H,2)
        lhs=np.linalg.norm(Ct@z)/np.sqrt(n)
        rhs=(eta*np.linalg.norm(z)+np.linalg.norm(E@z))/np.sqrt(n)
        worst["commutant_excess"]=max(worst["commutant_excess"],float(lhs-rhs))
        require(lhs<=rhs+tol,"exceptional commutant budget")
        checks["commutant_bound"]+=1

        # Exhaustive independent Rademacher covariance, including complex E.
        amp=Fraction(1,2*n)
        arr=np.array(list(itertools.product((-1,1),repeat=n)),float)*float(amp)
        projected=(Ediag@arr.T).T
        actual=float(np.mean(np.sum(np.abs(projected)**2,axis=1))/n)
        expected=float(amp**2)*r/n
        worst["covariance_error"]=max(worst["covariance_error"],abs(actual-expected))
        require(abs(actual-expected)<tol,"independent diagonal covariance")
        checks["random_covariance"]+=1

        # Match true angular eigenvalues across a short phase perturbation, and
        # test the general displacement-to-trace bound (not exact native QE).
        theta0=np.sort(np.angle(np.linalg.eigvals(U)))
        V=np.exp(1j*d)[:,None]*U
        theta1=np.sort(np.angle(np.linalg.eigvals(V)))
        delta=theta1-theta0-d.mean()
        sigma=float(np.sqrt(np.mean(delta**2)))
        for m in (-n,0,1,n,2*n):
            lhs=abs(np.mean(np.exp(1j*m*theta1))-
                    np.exp(1j*m*d.mean())*np.mean(np.exp(1j*m*theta0)))
            rhs=abs(m)*sigma
            worst["trace_excess"]=max(worst["trace_excess"],float(lhs-rhs))
            require(lhs<=rhs+tol,"normalized trace displacement")
            checks["trace_displacement"]+=1

        # Exact expected-count transport bound integrated numerically on a fine
        # uniform quadrature of the periodic common origin with tent test.
        pos=n*theta0/(2*np.pi)
        shifts=n*delta/(2*np.pi)
        origins=np.linspace(0,n,20001,endpoint=False)
        def tent_values(x):
            z=(x[:,None]-origins[None,:]+n/2)%n-n/2
            return np.maximum(0,1-np.abs(z)).sum(axis=0)
        obs=float(np.mean(np.abs(tent_values(pos+shifts)-tent_values(pos))))
        rhs=2*np.sum(np.abs(shifts))/n
        worst["local_coupling_excess"]=max(worst["local_coupling_excess"],obs-rhs)
        require(obs<=rhs+2e-4,"periodic common-origin transport")
        checks["local_coupling"]+=1

# Independence is needed for the rank covariance estimate: perfectly
# correlated entries aligned with one centered exceptional direction fail it.
for n in (4,8,16):
    x=np.r_[np.ones(n//2),-np.ones(n//2)]
    E=np.outer(x,x)/n
    amp=1/n
    actual=np.linalg.norm(E@(amp*x))**2/n
    require(actual>amp**2/n and abs(actual-amp**2)<tol,"correlated negative control")
    checks["correlated_negative_control"]+=1

# Exact sample slow selection exponents; no numerical claim about actual rates.
for N in (16,256,4096,65536):
    # On a synthetic diagonal selection with R=N^(1/4) and beta=N^(-1/8),
    # a=N^(1/32) makes a beta, a^2/R and a^2 r/N decrease as powers.
    for exponent in (Fraction(1,32)-Fraction(1,8),
                     Fraction(2,32)-Fraction(1,4),
                     Fraction(2,32)-Fraction(1,4),
                     Fraction(1,32)-1):
        require(exponent<0,"slow budget exponent")
        checks["budget"]+=1
print(json.dumps({"checks":checks,"worst":worst,"status":"PASS"},sort_keys=True))
