#!/usr/bin/env python3
"""Independent dense double-precision native kick/eigenvalue controls.

Builds A in position coordinates from the literal tridiagonal formula,
not from the projected Fourier-mass calculation in the theorem.
"""
import json
import numpy as np
from scipy.linalg import expm, eigvalsh

def require(cond):
    if not cond:
        raise ArithmeticError("Native matrix crossover control failed")

def r(q):
    return (1-np.cos(14*np.pi*q))*(1+np.cos(2*np.pi*q))

def native(n):
    x=np.arange(n)
    q=x/n
    midpoint=((x+pow(2,-1,n))%n)/n
    A=np.diag(np.cos(14*np.pi*q)+r(q)/10+r(q)*np.sin(2*np.pi*q)/100-0.1).astype(complex)
    forward=r(midpoint)*(-3-4j)/1000
    A[x,(x+1)%n]=forward
    A[(x+1)%n,x]=forward.conjugate()
    x,y=np.ix_(x,x)
    exponent=(-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n
    M=np.exp(2j*np.pi*exponent/n)/np.sqrt(n)
    return A,M

lim=1e-4
results=[]
for n in (101,105,127,165,251):
    A,M=native(n)
    require(np.max(np.abs(M@M.conj().T-np.eye(n))) < 5e-13)
    b=(A@M)/M
    kappa=(np.mean(np.abs(b-b.T)**2)/2
           -np.mean(np.abs((b-b.T.conjugate()).mean(axis=1))**2))
    require(abs(kappa-lim)<2e-15)
    err=[]
    for a in (.2,.1,.05,.025):
        vals=[]
        for t in (a,-a):
            U=expm(1j*t*A)@M
            R=U*U.T.conjugate()
            require(np.max(np.abs(R-R.T.conjugate()))<1e-15)
            vals.append(float(eigvalsh(R,subset_by_index=(n-1,n-1))[0]))
        err.append((1-.5*sum(vals))/a**2-lim)
    require(abs(err[-1])<1.5e-8)
    require(all(abs(a)>2.5*abs(b) for a,b in zip(err,err[1:])))
    results.append(dict(N=n,kappa_dense=f'{kappa:.12f}',finite_eigen_error=[f'{x:+.3e}' for x in err]))
print(json.dumps(dict(dims=results,alphas=[0.2,0.1,0.05,0.025],
    digits="IEEE binary64; comparisons use explicit tolerances"),indent=2))
