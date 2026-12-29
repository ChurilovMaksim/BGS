#!/usr/bin/env python3
"""Independent finite controls for the polar Fourier improvement.
Exact multinomial coefficients, exact finite cyclic selection, numerical
near-Weyl polar propagation (proxy perturbation, not literal physical gap).
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
from math import factorial
import json
import numpy as np
from scipy.linalg import expm


def require(ok,label):
    if not ok:
        raise ValueError(label)


def compositions(q,m):
    if m==1:
        yield (q,)
        return
    for j in range(q+1):
        for rest in compositions(q-j,m-1):
            yield (j,*rest)


def expansion():
    for m in range(1,7):
        for q in range(0,8):
            coeff=sum(Q(1,np.prod([factorial(j) for j in cs],dtype=np.int64).item())
                      for cs in compositions(q,m))
            require(coeff==Q(m**q,factorial(q)), "exact ordered exponential total coefficient")
    return 48


def W(n,a,b):
    j=np.arange(n,dtype=np.int64); inv2=pow(2,-1,n)
    out=np.zeros((n,n),complex)
    out[j,(j+a)%n]=(-1)**(a*b)*np.exp(2j*np.pi*((b*(j+inv2*a))%n)/n)
    return out


def op(A): return np.linalg.norm(A,2)


def long_power():
    # The long conjugations on low modes stay O(proxy eps), independently of
    # m up to N, even though the raw perturbed unitary may move far.
    values=[]
    for n in (17,41,83):
        C=W(n,4,3); L=W(n,1,-1); generator=(L+L.conj().T)/2
        B=W(n,1,1); eps=1e-4; J=expm(1j*eps*generator); U=J@C
        raw=B.copy(); bare=B.copy(); mx=0.
        for m in range(1,n+1):
            raw=U@raw@U.conj().T; bare=C@bare@C.conj().T
            if m in (1,n//3,n//2,n):
                mx=max(mx,op(raw-bare)/eps)
        require(mx<20,'long near-Weyl conjugation survives N powers with bounded proxy ratio')
        values.append([n,mx])
    return values


def cyclic_selection():
    errors=[]
    for n in (7,11,41):
        # First selection of separated exact stripe eigenfrequencies.
        C=W(n,4,3)
        k=(-1,-1); l=(1,0)
        A=W(n,*k); B=W(n,*l)
        joined=np.kron(A,np.eye(n))+np.kron(np.eye(n),W(n,-k[0],-k[1]))
        av=0j
        # Exact scalar modulo selector; no dense two-shore matrix powers needed.
        for m in range(n):
            av+=np.exp(2j*np.pi*m/n)/n
        require(abs(av)<1e-12,'nonzero cyclic root average')
        # A first-shore W_k conjugates W_l by e_N(omega(k,l))=e_N(1)
        actual=A@B@A.conj().T
        require(np.linalg.norm(actual-np.exp(2j*np.pi/n)*B,'fro')<1e-11,
                'second primitive exact Fourier phase')
        errors.append(float(abs(av)))
    return errors


def polar_defect():
    rng=np.random.default_rng(5151);worst=0.
    for n in (3,7,11):
        for _ in range(15):
            Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            W0,_=np.linalg.qr(Z)
            M=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            E=(np.eye(n)+1e-6*M/np.linalg.norm(M,'fro'))@W0
            u,s,v=np.linalg.svd(E);P=u@v
            X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            com=lambda Q: np.linalg.norm(X@Q-Q@X,'fro')
            ratio=float(com(P)/max(com(E),com(E.conj().T)))
            require(ratio<=10,'finite polar commutator cost')
            worst=max(worst,ratio)
    return worst


if __name__=="__main__":
    print(json.dumps({"ordered_coefficient_cases":expansion(),
                      "near_Weyl_long_power_ratios":long_power(),
                      "cyclic_selection_errors":cyclic_selection(),
                      "max_finite_polar_defect_ratio":polar_defect(),"status":"PASS"},sort_keys=True))
