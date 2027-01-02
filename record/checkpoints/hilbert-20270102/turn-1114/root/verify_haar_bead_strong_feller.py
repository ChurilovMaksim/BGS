"""Finite exact-structure controls. Not an empirical proof of limiting TV."""
import sys
if sys.flags.optimize:
    raise RuntimeError("Run without -O or -OO; assertions are required.")
import json
import numpy as np
from scipy.optimize import brentq
rng=np.random.default_rng(20270102)
root_checks=jac_checks=cauchy_checks=inverse_checks=limit_checks=0
def k(z,n): return np.cos(np.pi*z/n)/(n*np.sin(np.pi*z/n))
def kp(z,n): return -np.pi/(n*n*np.sin(np.pi*z/n)**2)
def roots(x,e,c,n):
    xx=np.r_[x,x[0]+n]
    f=lambda y:np.dot(e,k(y-x,n))-c*np.sum(e)/n
    return np.array([brentq(f,xx[j]+1e-10,xx[j+1]-1e-10,xtol=1e-12) for j in range(len(x))])
for n in (5,7,11,17,31):
    for rep in range(10):
        x=np.sort(rng.uniform(0,n,n))
        # keep gaps away from machine degeneracy
        if np.min(np.diff(np.r_[x,x[0]+n]))<1e-4:continue
        for phi in (.19,.83,np.pi,5.73):
            c=1/np.tan(phi/2)
            e=rng.uniform(.25,2.1,n)
            y=roots(x,e,c,n)
            v=np.sqrt(e/e.sum())
            U=(np.eye(n)+(np.exp(1j*phi)-1)*np.outer(v,v))@np.diag(np.exp(2j*np.pi*x/n))
            yp=np.sort(np.angle(np.linalg.eigvals(U))%(2*np.pi)*n/(2*np.pi))
            assert np.max(abs(np.sort(y%n)-yp))<3e-9
            root_checks+=n
            # exact normalized raw coefficients, determinant residue inversion
            z=np.exp(2j*np.pi*x/n); q=np.exp(2j*np.pi*y/n)
            ehat=[]
            for j in range(n):
                ehat.append(-np.prod(z[j]-q)/((np.exp(1j*phi)-1)*z[j]*np.prod(z[j]-np.delete(z,j))))
            assert np.max(abs(np.asarray(ehat)-e/e.sum()))<1e-8
            inverse_checks+=n
            # implicit finite Jacobian after exact Haar denominator multiplication
            ix=np.arange(min(n-1,4))
            J=(k(y[ix,None]-x[ix][None,:],n)-c/n)/(-np.sum(e[None,:]*kp(y[ix,None]-x[None,:],n),axis=1)[:,None])
            for jj,j in enumerate(ix):
                ep=e.copy();em=e.copy();delta=1e-5
                ep[j]+=delta;em[j]-=delta
                fd=(roots(x,ep,c,n)[ix]-roots(x,em,c,n)[ix])/(2*delta)
                assert np.max(abs(fd-J[:,jj]))<2e-6
                jac_checks+=len(ix)
# Real Cauchy maps, compare closed determinant + exact inverse uniqueness.
for d in range(1,9):
    for rep in range(50):
        x=np.cumsum(rng.uniform(.3,1.8,d+1));y=x[:-1]+rng.uniform(.1,.9,d)*np.diff(x)
        A=1/(y[:,None]-x[:-1][None,:])
        prod=lambda z:np.prod([z[i]-z[j] for i in range(len(z)) for j in range(i)])
        det=(-1)**(d*(d-1)//2)*prod(y)*prod(x[:-1])/np.prod(y[:,None]-x[:-1][None,:])
        assert abs(np.linalg.det(A)-det)<1e-7*max(1.,abs(det))
        z=rng.uniform(.3,1.8,d)
        assert np.max(abs(np.linalg.solve(A,A@z)-z))<1e-8
        cauchy_checks+=2
        # at fixed local poles, finite shifted kernel and derivative approach Cauchy.
        for n in (128,512,2048):
            c=.7
            z0=y[:,None]-x[:-1][None,:]
            AN=k(z0,n)-c/n
            assert np.max(abs(AN-1/(np.pi*z0))) <= 4/n
            assert np.max(abs(kp(z0,n)+1/(np.pi*z0**2))) <= 4/n**2
            limit_checks+=2
print(json.dumps({"true_cyclic_eigenroot_checks":root_checks,"exact_residue_inverse_checks":inverse_checks,"finite_raw_implicit_jacobian_checks":jac_checks,"real_cauchy_determinant_and_inverse_checks":cauchy_checks,"local_kernel_derivative_limit_controls":limit_checks,"scope":"finite controls only; no empirical proof of total variation convergence","seed":20270102},sort_keys=True))
