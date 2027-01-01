#!/usr/bin/env python3
"""Finite exact-identity numerical control; no microscopic limit claimed."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np,json
rng=np.random.default_rng(20270101)
def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(z);d=np.diag(r);return q*(d/abs(d))
def poisson(U,X,t,eta):
    n=len(U); ang=np.angle(np.linalg.eigvals(U));a=2*np.pi*(X+t)/n-ang;s=2*np.pi*eta/n
    return np.sum(np.sinh(s)/(n*(np.cosh(s)-np.cos(a))))
checks=0; maxratio=0.; maxderiv=0.; maxdensity=0.
for n in [3,5,8,11,17,31]:
    I=np.eye(n)
    for r in sorted(set([1,2,min(5,n)])):
        E=haar(n)[:,:r];B=haar(r);D=I+E@(B-np.eye(r))@E.conj().T
        for U in [I,np.diag(np.exp(2j*np.pi*(np.arange(n)//2)/n)),haar(n)]:
            W=D@U
            for eta in [.4,1.3,4.0]:
                X=rng.uniform(0,n);t=rng.uniform(-2,2);z=np.exp(2j*np.pi*(X+t+1j*eta)/n)
                G=E.conj().T@np.linalg.solve(I-z*U.conj().T,E)
                S=np.eye(r)-np.linalg.inv(G)
                q=np.linalg.det(G)*np.linalg.det(np.eye(r)-S@B.conj().T)
                direct=np.linalg.det(I-z*W.conj().T)/np.linalg.det(I-z*U.conj().T)
                er=abs(q-direct)/max(1,abs(direct));maxratio=max(maxratio,er)
                assert er<3e-10
                Gdot=(2j*np.pi/n)*E.conj().T@np.linalg.solve(I-z*U.conj().T,np.linalg.solve(I-z*U.conj().T,z*U.conj().T@E))
                K=np.eye(r)-(G-np.eye(r))@(B.conj().T-np.eye(r))
                Kdot=-Gdot@(B.conj().T-np.eye(r))
                logderiv=np.trace(np.linalg.solve(K,Kdot))
                dU=-2j*np.pi/n*np.trace(np.linalg.solve(I-z*U.conj().T,z*U.conj().T))
                dW=-2j*np.pi/n*np.trace(np.linalg.solve(I-z*W.conj().T,z*W.conj().T))
                er=abs(logderiv-(dW-dU));maxderiv=max(maxderiv,er);assert er<3e-10
                er=abs((-logderiv.imag/np.pi)-(poisson(W,X,t,eta)-poisson(U,X,t,eta)));maxdensity=max(maxdensity,er);assert er<3e-10
                checks+=3
print(json.dumps(dict(status='PASS',checks=checks,max_ratio_error=maxratio,max_derivative_error=maxderiv,max_density_error=maxdensity),sort_keys=True))
