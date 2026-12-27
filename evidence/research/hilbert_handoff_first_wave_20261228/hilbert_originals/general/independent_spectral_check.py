#!/usr/bin/env python3
"""Independent spectral cross-check: fixed-s conditional Haar Jacobian and shared signs A2."""
import numpy as np
from itertools import combinations
from math import factorial, pi
from numpy.polynomial import Polynomial as Poly

def delta(z):
    return np.prod([z[j]-z[i] for i,j in combinations(range(len(z)),2)], dtype=complex)

def cot(x): return np.cos(x)/np.sin(x)

def positions(theta,s,w):
    out=[]
    h=cot(pi*s)
    for i,lo0 in enumerate(theta):
        hi0=theta[i+1] if i+1<len(theta) else theta[0]+2*pi
        lo,hi=lo0,hi0
        for _ in range(65):
            mid=(lo+hi)/2
            val=w@cot((mid-theta)/2)-h
            if val>0:lo=mid
            else:hi=mid
        out.append((lo+hi)/2)
    return np.array(out)

def residue(theta,phi):
    la=np.exp(1j*theta);nu=np.exp(1j*phi);a=np.exp(1j*np.sum(phi-theta))
    return np.array([np.prod(lam-nu)/((1-a)*lam*np.prod(lam-np.delete(la,j))) for j,lam in enumerate(la)])

def a2(theta,psi,t,h):
    n=len(theta); la=np.exp(1j*theta);rho=np.exp(1j*psi);d=len(psi)
    factors=[Poly([r,-1]) for r in rho]
    def polprod(fs):
        p=Poly([1])
        for f in fs:p*=f
        return p
    D=polprod(factors)
    Q=(1+1j*h*sum(t)/n)*D
    for j in range(d):
        Q+=(t[j]/n)*Poly([rho[j],1])*polprod(f for l,f in enumerate(factors) if l!=j)
    q=Q.trim(tol=1.e-12)
    assert q.degree()<=d
    coefs=(cot((psi[:,None]-theta[None,:])/2)-h)/n
    direct=1/np.prod(1-1j*t@coefs)
    polys=np.prod(D(la))/np.prod(q(la))
    pu=lambda z:np.prod(z-la)
    roots=q.roots();prodpu=q.coef[-1]**n*((-1)**(n*len(roots)))*np.prod([pu(z) for z in roots],dtype=complex)
    resultants=np.prod([pu(r) for r in rho])/prodpu
    assert np.min(np.abs(1-1j*t@coefs))>=1-1e-14
    return max(abs(direct-polys),abs(direct-resultants)),q.degree()

def main():
    rng=np.random.default_rng(1168)
    jacerr=reserr=phierr=chierr=0
    cases=signs=chars=0
    for n in (2,3,5,7):
        for trial in range(10):
            theta=np.sort(2*pi*(np.arange(n)+rng.uniform(.14,.86,n))/n)
            w=rng.uniform(.25,1.4,n);w/=sum(w)
            s=rng.uniform(.11,.88)
            phi=positions(theta,s,w)
            a=np.exp(2j*pi*s);la=np.exp(1j*theta);nu=np.exp(1j*phi)
            # Directly diagonalize the unitary, not the rational secular function.
            e=np.sqrt(w);Us=(np.eye(n)+(a-1)*np.outer(e,e))@np.diag(la)
            eig=np.linalg.eigvals(Us)
            phierr=max(phierr,max(min(abs(z-eig)) for z in nu))
            assert abs(sum(phi-theta)-2*pi*s)<1e-12
            res=residue(theta,phi)
            reserr=max(reserr,max(abs(res-w)))
            step=2.e-6; cols=[]
            for j in range(n-1):
                change=np.zeros(n);change[j]=step;change[-1]=-step
                cols.append(((residue(theta,phi+change)-residue(theta,phi-change))/(2*step)).real[:-1])
            actual=abs(np.linalg.det(np.transpose(cols)))
            formula=abs(delta(nu))/(abs(1-a)**(n-1)*abs(delta(la)))
            jacerr=max(jacerr,abs(actual/formula-1));cases+=1
            psi=rng.uniform(-2*pi,4*pi,5)
            for x in psi:
                for y in psi:
                    if y<x:continue
                    native=np.sum(np.floor((y-theta)/(2*pi))-np.floor((x-theta)/(2*pi)))
                    pert=np.sum(np.floor((y-phi)/(2*pi))-np.floor((x-phi)/(2*pi)))
                    su=int(w@cot((x-theta)/2)<=cot(pi*s))
                    sv=int(w@cot((y-theta)/2)<=cot(pi*s))
                    assert pert==native+sv-su
                    signs+=1
            for d in (1,2,4):
                for t in (np.zeros(d),rng.normal(size=d),np.ones(d)*.15):
                    err,k=a2(theta,psi[:d],t,cot(pi*s));chierr=max(chierr,err);chars+=1
                if d>=2:
                    err,k=a2(theta,np.repeat(psi[0],d),rng.normal(size=d),cot(pi*s));chierr=max(chierr,err);chars+=1
    # Degree collapse exactly (N=2, h=0, one endpoint, t=N).
    err,k=a2(np.array([0.,pi]),np.array([pi/2]),np.array([2.]),0.)
    assert k==0 and err<1.e-12
    assert jacerr<2.e-7 and reserr<1.e-12 and phierr<1.e-12 and chierr<5.e-9
    print(f"Random-port audit: {cases} fixed-phase Jacobians (max relative error {jacerr:.2g}); residues {reserr:.2g}; direct eigenvalues {phierr:.2g}.")
    print(f"Common-sign interval identity: {signs} windows incl. seam and zero length; {chars} A2 characteristic/resultant comparisons (max absolute {chierr:.2g}), plus degree-zero collapse.")

if __name__=="__main__":main()

