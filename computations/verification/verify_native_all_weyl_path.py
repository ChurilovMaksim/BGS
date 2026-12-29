#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
from itertools import product
import numpy as np
from scipy.linalg import schur

def hsn(a): return float(np.linalg.norm(a,'fro'))

def weyl(n,a,b):
    # Consistent finite ordinary phases; only unitarity/orthogonality used.
    z=np.exp(2j*np.pi*a*np.arange(n)/n)
    X=np.roll(np.eye(n,dtype=complex),b,axis=0)
    return np.exp(-1j*np.pi*a*b/n)*z[:,None]*X

def exp_herm(a,t):
    e,v=np.linalg.eigh(a)
    return (v*np.exp(1j*t*e))@v.conj().T

def exact_length_controls():
    tests=0
    for lengths in product(range(4),repeat=5):
        tot=sum(lengths)
        for t in range(6):
            assert sum(lengths[:t])<=tot
            for c in range(4):
                assert sum(c*l for l in lengths[:t])<= c*tot
                tests+=1
    return tests

def fixture(n,seed):
    rng=np.random.default_rng(seed)
    q,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    th=np.linspace(-np.pi,np.pi,n,endpoint=False)
    if seed%2:
        th[1]=th[0]
    U=(q*np.exp(1j*th))@q.conj().T
    V=U.copy()
    generators=[]
    for a,b in [(n//2,1),(0,n//2),(2,n//2),(-2,-1)]:
        W=weyl(n,a,b)
        alpha=rng.normal()+1j*rng.normal()
        H=(alpha*W+np.conj(alpha)*W.conj().T)/2
        generators.append((H,abs(alpha)))
        assert abs(np.trace(H))<1e-10
    lenpath=0.
    order=[]
    count=0
    max_diff=max_diff_quot=max_rank=max_telescope=0.
    for j,(H,a) in enumerate(generators):
        dur=.22+.11*j
        E=exp_herm(H,dur/n)
        order.append(E)
        V=E@V
        lenpath+=dur*a
        assert np.linalg.norm(V-U,2)<=lenpath/n+1e-11
        # True finite adjoint power telescope; no claim about asymptotic row mass.
        for t in range(5):
            pu=np.linalg.matrix_power(U,t)
            pv=np.linalg.matrix_power(V,t)
            actual=hsn(pv@H@pv.conj().T-pu@H@pu.conj().T)/np.sqrt(n)
            bound=2*t*a*lenpath/n
            assert actual<=bound+1e-10
            max_telescope=max(max_telescope,max(0.,actual-bound))
        for X in (0.,.17,.49,.93):
            z=1.3
            d=1e-5
            v=V*np.exp(-2j*np.pi*X)
            I=np.eye(n)
            R=np.linalg.inv(n*(v-I)-z*I)
            R2=np.linalg.inv(n*(exp_herm(H,d/n)@v-I)-z*I)
            derivative=-1j*R@H@v@R
            max_diff=max(max_diff,abs(hsn(derivative)-hsn(R@H@R)))
            assert max_diff<1e-11
            err=hsn((R2-R)/d-derivative)
            max_diff_quot=max(max_diff_quot,err)
            assert err<1e-3
            def effect(W):
                D,Q=schur(W,output='complex')
                e=np.diag(D)
                t=n*np.angle(e)/(2*np.pi)
                f=np.maximum(0.,1-np.abs(t)/1.1)
                return (Q*f)@Q.conj().T,t
            M,t=effect(v)
            M2,t2=effect(exp_herm(H,d/n)@v)
            r=int(np.linalg.matrix_rank((M2-M)/d,tol=1e-6))
            # Finite roundoff may create very tiny extra singular values.
            cap=2*np.count_nonzero(np.abs(t)<=2.1)
            assert r<=cap, (n,X,r,cap)
            max_rank=max(max_rank,r)
            count+=1
    reversed_path=U.copy()
    for E in reversed(order):
        reversed_path=E@reversed_path
    # Generators are intentionally noncommuting; endpoint ordering matters.
    assert hsn(V-reversed_path)>1e-8
    return count,max_diff,max_diff_quot,max_rank,max_telescope

def main():
    length=exact_length_controls()
    rows=[fixture(n,100*n+i) for n in (5,9,17,25) for i in range(4)]
    print(json.dumps(dict(status='PASS',scope='exact length controls and noncommuting finite Weyl-pulse fixtures only, no native decay or asymptotic verification',
      exact_length_controls=length,matrix_controls=sum(r[0] for r in rows),
      max_derivative_HS_identity_error=max(r[1] for r in rows),
      max_resolvent_derivative_difference_quotient_error=max(r[2] for r in rows),
      max_finite_effect_difference_rank=max(r[3] for r in rows),
      max_adjoint_telescope_excess=max(r[4] for r in rows))))
if __name__=='__main__': main()
