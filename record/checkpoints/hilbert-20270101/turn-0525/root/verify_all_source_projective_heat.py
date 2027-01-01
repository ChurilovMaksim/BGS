"""Finite exact-structure controls for all-source projective heat."""
import sys
if sys.flags.optimize:
    raise RuntimeError("Run without -O or -OO; assertions are required.")
import json
import numpy as np
from numpy.polynomial.hermite import hermgauss
rng=np.random.default_rng(20270101)
brackets=0
sqrt_checks=0
radial_checks=0
cap_checks=0
def root(a):
    s,v=np.linalg.eigh((a+a.T)/2)
    assert s.min()>-1e-8
    return (v*np.sqrt(np.maximum(s,0)))@v.T
for n in (3,5,7,9):
    I=np.eye(n,dtype=complex)
    lie=[]
    for a in range(n):
        X=np.zeros_like(I);X[a,a]=1j/np.sqrt(n);lie.append(X)
    for a in range(n):
        for b in range(a+1,n):
            X=np.zeros_like(I);X[a,b]=1/np.sqrt(2*n);X[b,a]=-1/np.sqrt(2*n);lie.append(X)
            X=np.zeros_like(I);X[a,b]=1j/np.sqrt(2*n);X[b,a]=1j/np.sqrt(2*n);lie.append(X)
    lie=np.asarray(lie)
    for rep in range(5):
        U,rr=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
        U=U@np.diag(np.diag(rr)/abs(np.diag(rr)))
        p=[n]+[np.trace(np.linalg.matrix_power(U,j)) for j in range(1,13)]
        for t,u in ((.1,0.),(.64,.13),(1.6,.9),(2.3,2.1)):
            D=[]
            for j in range(1,7):
                jac=j*np.einsum("aij,ji->a",lie,np.linalg.matrix_power(U,j))*np.exp(-j*(t-u)/2)/np.sqrt(j)
                D.append(jac)
            D=np.asarray(D)
            for j in range(1,7):
                for k in range(1,7):
                    conj=np.dot(D[j-1],D[k-1].conj())
                    pseudo=np.dot(D[j-1],D[k-1])
                    if j==k: expc=j*np.exp(-j*(t-u))
                    else:
                        pjk=p[j-k] if j>k else np.conj(p[k-j])
                        expc=np.sqrt(j*k)/n*np.exp(-(j+k)*(t-u)/2)*pjk
                    expp=-np.sqrt(j*k)/n*np.exp(-(j+k)*(t-u)/2)*p[j+k]
                    assert abs(conj-expc)<2e-10
                    assert abs(pseudo-expp)<2e-10
                    brackets+=2
            R=np.vstack([D.real,D.imag])
            aa=R@R.T
            d=np.arange(1,7)*np.exp(-np.arange(1,7)*(t-u))/2
            bb=np.diag(np.tile(d,2))
            eps=np.linalg.norm(aa-bb,ord=2)
            assert np.linalg.norm(root(aa)-root(bb),'fro')**2<=aa.shape[0]*eps+1e-8
            sqrt_checks+=1
# Hard cases: rank-deficient noncommuting covariance matrices.
for n in (2,4,8,12):
    for rank in (1,n//2,n):
        for rep in range(10):
            U=rng.normal(size=(n,rank)); V=rng.normal(size=(n,rank))
            A=U@U.T; B=V@V.T
            assert np.linalg.norm(root(A)-root(B),'fro')**2 <= n*np.linalg.norm(A-B,ord=2)+1e-8
            sqrt_checks+=1
nodes,weights=hermgauss(9); weights=weights/np.sqrt(np.pi)
for v in (.01,.2,.7,1.):
    for amp in (0.,.04,.5,1.5,4.):
        for theta in (0.,.7,1.9,5.):
            z=np.sqrt(v)*(nodes[:,None]+1j*nodes[None,:])+amp*np.exp(1j*theta)
            ww=weights[:,None]*weights[None,:]
            statistic=amp**2*(abs(z)**2-v)
            mean=np.sum(ww*statistic); var=np.sum(ww*(statistic-mean)**2)
            assert abs(mean-amp**4)<1e-10
            assert abs(var-amp**4*(v*v+2*v*amp**2))<1e-8
            radial_checks+=1
# Actual simple quantile spectra, not asserted to prove asymptotics.
for n in (41,101,401,1001):
    for t in (.2,.8,1.8):
        for source in (0,1,2):
            angle=2*np.pi*(np.arange(n)+.5)/n
            if source==1: angle=angle+.13*np.sin(3*angle)
            if source==2: angle=angle+.06*np.sin(5*angle)+.1*np.cos(angle)
            J=int(np.ceil(4*np.log(n)/t))
            j=np.arange(1,J+1)
            p=np.exp(1j*j[:,None]*angle).sum(axis=1)
            mu=np.exp(-t*j/2)*p/np.sqrt(j)
            E4=float(np.sum(abs(mu)**4)); E2=float(np.sum(abs(mu)**2))
            assert E2<=np.sqrt(J*E4)+1e-10
            k=int(np.argmax(abs(mu)))
            assert np.max(np.sqrt(j[:k+1])*abs(mu[:k+1]))<=np.sqrt(j[k])*abs(mu[k])+1e-10
            assert np.sqrt(j[k])*abs(mu[k])/n<=np.exp(-t*j[k]/2)+1e-12
            cap_checks+=3
print(json.dumps({"actual_complex_bracket_checks":brackets,"psd_sqrt_coupling_checks":sqrt_checks,"radial_gaussian_quadratures":radial_checks,"true_finite_spectrum_caps":cap_checks,"scope":"finite controls only; no empirical proof of the limiting TV theorem","seed":20270101},sort_keys=True))
