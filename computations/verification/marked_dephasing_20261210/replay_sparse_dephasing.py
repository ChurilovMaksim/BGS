#!/usr/bin/env python3
"""Finite synthetic checks of the separated and sparse-collision dephasing algebra."""
import json
from math import comb
from fractions import Fraction
import numpy as np
from scipy.integrate import quad


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def main():
    rng = np.random.default_rng(20261210)
    spectral = []
    for n in (3, 5, 17, 61):
        for style in ("clock", "jitter", "cluster"):
            base = np.arange(n) / n
            x = (np.sort(rng.uniform(0, .15, n)) if style == "cluster" else
                 np.mod(base + (rng.uniform(-.4,.4,n)/n if style == "jitter" else 0), 1))
            delta = float(np.min(np.diff(np.r_[np.sort(x),np.min(x)+1])))
            differences = x[:,None] - x[None,:]
            np.fill_diagonal(differences, 1)
            csc = 1/np.sin(np.pi*differences)
            np.fill_diagonal(csc, 0)
            T, M = n+3, 17*n
            K = sum(np.exp(2j*np.pi*m*differences) for m in range(M+1,M+T+1))/T
            np.fill_diagonal(K, 0)
            closed = (
                np.exp(2j*np.pi*(M+T+.5)*differences) -
                np.exp(2j*np.pi*(M+.5)*differences)
            ) * csc / (2j*T)
            require(np.max(np.abs(K-closed)) < 4e-12, "separated geometric identity")
            spectral.append(float(T*delta*np.linalg.norm(K,2)))
    errors = []
    for n in (5,17,51):
        for T in (2*n,10*n,200*n):
            for style in ("clock","duplicated","outliers"):
                x=np.arange(n)/n
                if style!="clock":
                    j=max(1,n//8)
                    x[:j]=x[j] if style=="duplicated" else x[j]+1e-8*np.arange(j)
                u=np.exp(2j*np.pi*rng.random(n))
                v=np.exp(2j*np.pi*rng.random(n))
                m=np.arange(3*T+1,4*T+1)
                lag,delta=7,2/T
                d=np.abs(x[:,None]-x[None,:])
                p=np.count_nonzero(np.minimum(d,1-d)<=delta)-n
                z=np.exp(2j*np.pi*(m[:,None]+lag)*x)@u
                w=np.exp(2j*np.pi*m[:,None]*x)@v
                err=abs(np.mean(z*w.conj())/n-np.mean(u*v.conj()*np.exp(2j*np.pi*lag*x)))
                bound=1/(T*delta)+p/n
                require(err < 12*bound, "finite sparse dephasing check")
                errors.append(float(err/bound))
    sandwich_cases=0
    for delta in (0.01,0.05,0.5):
        a,b=0.5,0.5+round(2/delta)
        def s(x): return np.sinc(delta*x/2)
        def env(x): return 20*(s(x)**2+s(x-1/delta)**2)
        for t in np.linspace(-12,14,53):
            x=a+t/delta
            v=quad(lambda u: 0.75*delta*s(x-u)**4,a,b,epsabs=1e-12)[0]
            pad=env(x-a)+env(x-b)
            require(abs(float(a <= x <= b)-v) <= pad+1e-10,"explicit bandlimited sandwich")
            sandwich_cases+=1
    def spline(v):
        return sum((-1)**k*comb(4,k)*max(0,2*(1+v)-k)**3 for k in range(5))/4
    points=[Fraction(j,100) for j in range(-120,121)]
    require(spline(Fraction(0))==1 and spline(Fraction(1))==0,"exact spline normalization")
    for x in points:
        require(spline(x)==spline(-x) and 0<=spline(x)<=1,"exact kernel Fourier profile")
        require(abs(x)<1 or spline(x)==0,"exact Fourier support")
    signs=[]
    for n in (5,17,51):
        for factor in (3,12):
            T=factor*n
            M,lag=17*n,2
            x=np.mod(np.arange(n)/n+rng.uniform(-.45,.45,n)/n,1)
            u=rng.normal(size=n)+1j*rng.normal(size=n)
            v=rng.normal(size=n)+1j*rng.normal(size=n)
            psi=((x[:,None]-x[None,:]+.5)%1)-.5
            delta=2/T
            pair_mask=np.abs(psi)<=delta
            multiplier=np.zeros((n,n))
            multiplier[pair_mask]=[float(spline(w/delta)) for w in psi[pair_mask]]
            a=u*np.exp(2j*np.pi*lag*x)
            z=(a[:,None]*v[None,:].conj())
            main=np.sum(z*np.exp(2j*np.pi*(M+(T+1)/2)*psi)*np.sinc(T*psi)*multiplier)/n
            m=np.arange(M+1,M+T+1)
            direct=np.mean((np.exp(2j*np.pi*m[:,None]*x)@a)*
                           (np.exp(2j*np.pi*m[:,None]*x)@v).conj())/n
            E=lambda c:np.sum(np.abs(c[:,None]*c[None,:])*pair_mask)
            proxy=np.sqrt(E(a)*E(v))/(n*T*delta)
            require(abs(main-direct)<400*proxy,"finite signed localization")
            signs.append(float(abs(main-direct)/proxy))
    print(json.dumps({"separated_cases":len(spectral),"sparse_cases":len(errors),
                      "exact_spline_cases":len(points),"signed_cases":len(signs),
                      "max_signed_error_divided_by_proxy":max(signs),
                      "sandwich_cases":sandwich_cases,
                      "max_Tdelta_G":max(spectral),"max_error_divided_by_proxy":max(errors),
                      "scope":"synthetic finite checks, not a spectral limit"}))


if __name__=="__main__":
    main()
