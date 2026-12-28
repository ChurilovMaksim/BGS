#!/usr/bin/env python3
"""Independent, rational full Jacobian check via directly differentiating every chord.
No Christoffel inverse moment differentiation is used to form the angle derivative matrix.
"""
import math
import random
import json
from fractions import Fraction as F
import numpy as np
from scipy.optimize import least_squares

if not __debug__:
    raise SystemExit("refusing optimized mode: assertions are verification guards")


def check(ok,label):
    if not ok: raise AssertionError(label)


def det(M):
    M=[a[:] for a in M];d=F(1);n=len(M)
    for i in range(n):
        k=next((k for k in range(i,n) if M[k][i]),None)
        if k is None: return F(0)
        if k!=i: M[i],M[k]=M[k],M[i];d=-d
        a=M[i][i];d*=a
        for j in range(i+1,n):
            rat=M[j][i]/a
            for l in range(i+1,n): M[j][l]-=rat*M[i][l]
    return d


def power(z,h):
    if h<0: return power((z[0],-z[1]),-h)
    a,b=F(1),F(0)
    for _ in range(h): a,b=a*z[0]-b*z[1],a*z[1]+b*z[0]
    return a,b


def rational_check(u):
    N=len(u);m=N//2
    z=[((1-v*v)/(1+v*v),2*v/(1+v*v)) for v in u]
    # Remove common product of sqrt(1+u_k^2) to avoid all radical arithmetic.
    a=[(1+t*t)**(m-1)/math.prod(abs(t-s) for j,s in enumerate(u) if i!=j) for i,t in enumerate(u)]
    A=[v/sum(a) for v in a];check(sum(A[::2])==sum(A[1::2])==F(1,2),"parity balance")
    # Positive-edge representation via recursive open interval for first edge.
    lo=F(0);hi=None;b0,d=F(0),F(1)
    for v in A:
        b0,d=v-b0,-d
        if d<0: hi=b0 if hi is None else min(hi,b0)
        else: lo=max(lo,-b0)
    check(hi is not None and lo<hi,"open edge interval")
    # Real block representation of Hermitian T. Trace of its inverse is twice trace(T^-1).
    T=[];Te=[]
    for parity, dest in [(0,T),(1,Te)]:
        re=[[sum(2*A[j]*power(z[j],i-k)[0] for j in range(parity,N,2)) for k in range(m)] for i in range(m)]
        im=[[sum(2*A[j]*power(z[j],i-k)[1] for j in range(parity,N,2)) for k in range(m)] for i in range(m)]
        dest.extend([re[i]+[-s for s in im[i]] for i in range(m)]+[im[i]+re[i] for i in range(m)])
    check(T==Te,"two parity Toeplitz quadratures")
    dt=det(T);check(dt>0,"positive Gram determinant")
    trace=sum(det([[T[i][j] for j in range(N) if j!=h] for i in range(N) if i!=h]) for h in range(N))/(2*dt)
    # Direct differential of log magnitudes a_i. Common normalizations cancel in log ratios.
    L=[]
    for i,t in enumerate(u):
        rr=[(1+v*t)/(2*(t-v)) if k!=i else F(0) for k,v in enumerate(u)]
        rr[i]=-sum(rr); L.append(rr)
    J=[]
    for i in range(2,N):
        ref=i%2; J.append([L[i][j]-L[ref][j] for j in range(1,N)])
    J.append([F(1) if j%2==1 else F(-1) for j in range(1,N)])
    check(abs(det(J))==math.factorial(m-1)**2 * trace,"exact augmented volume Jacobian")
    check(trace>=m,"trace lower bound");return trace


def A_sigma(x):
    N=len(x); C=abs(2*np.sin((x[:,None]-x[None,:])/2))
    np.fill_diagonal(C,1.);v=-np.sum(np.log(C),axis=1)
    A=np.exp(v-np.max(v));A/=sum(A)
    return A,float(np.sum(x[1::2]-x[::2]))


def unpack(v):
    a=np.r_[0,v];w=np.exp(a-np.max(a));gaps=2*np.pi*w/sum(w)
    return np.r_[0,np.cumsum(gaps[:-1])]


def inverse(B,sigma):
    N=len(B);A=B+np.roll(B,1); target=np.r_[np.log(A[2:]/A[np.arange(2,N)%2]),sigma]
    def fn(v):
        x=unpack(v);a,s=A_sigma(x)
        return np.r_[np.log(a[2:]/a[np.arange(2,N)%2]),s]-target
    res=least_squares(fn,np.zeros(N-1),xtol=1e-14,gtol=1e-14,ftol=1e-14,max_nfev=500)
    check(np.max(abs(res.fun))<1e-8,"interior inverse");return unpack(res.x)


def test():
    rng=random.Random(277622);exact=0
    for m in range(2,7):
        for j in range(3):
            u=[F(x,5) for x in sorted(rng.sample(range(-24,25),2*m))]
            rational_check(u);exact+=1
    # Degree-2 exact equality possible using rational half-angle parametrization of antipodal pairs.
    check(rational_check([F(-3),F(-2),F(1,3),F(1,2)])==2,"equality at two interlacing antipodal pairs")
    rn=np.random.default_rng(2781); tests=0;worst=0.
    for n in [4,6,8,10]:
        for param in [1.5,4.0,12.0]:
            B=rn.dirichlet(np.ones(n)*param)/2
            spectra=[]
            for sigma in [.48,1.57,2.4,4.2,5.63]:
                x=inverse(B,sigma);a,s=A_sigma(x)
                e=max(np.max(abs(a-B-np.roll(B,1))),abs(s-sigma))
                check(e<2e-8,"dual simplex realization")
                spectra.append(x);tests+=1;worst=max(worst,e)
            check(max(abs(spectra[0]-spectra[-1]))>.1,"sigma distinguishes actual degenerate unaugmented fiber")
    return dict(exact_rational_augmented_Jacobians=exact+1,independent_arbitrary_interior_fixtures=tests,
        max_inverse_error=worst,distinct_fixed_amplitude_fibers=12,coordinate_rectangle_equality=1)


if __name__=="__main__":
    print(json.dumps(test(),sort_keys=True))
