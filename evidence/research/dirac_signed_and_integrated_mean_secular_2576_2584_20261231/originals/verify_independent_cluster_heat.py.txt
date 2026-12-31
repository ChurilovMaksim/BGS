"""Independent finite kernels in the attractive secular heat cluster audit."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
import cmath
import itertools
import json
import math
import numpy as np
from numpy.polynomial import polynomial as poly
from numpy.polynomial.hermite_e import hermegauss

def trim(a):
    a=list(a)
    while a and not a[-1]:a.pop()
    return a
def rem(a,b):
    a=trim(a)
    while len(a)>=len(b):
        top=a[-1]/b[-1]
        l=len(a)-len(b)
        for i,v in enumerate(b):a[l+i]-=v*top
        a=trim(a)
    return a
def variations(sign):
    return sum(a!=b for a,b in zip(sign,sign[1:]))
def main():
    H=[[F(1)],[F(0),F(1)]]
    roots=0
    for k in range(2,17):
        h=[F(0)]+H[-1]
        for j,c in enumerate(H[-2]):h[j]-=(k-1)*c
        H.append(h)
        # Compare the direct Gaussian moment polynomial at z=i*x to i^k He_k(x).
        for j in range(k+1):
            t=k-j
            expected=F(0) if t%2 else F(math.comb(k,t)*math.prod(range(1,t,2))*(-1)**(t//2))
            assert h[j]==expected
        P=[h,[j*h[j] for j in range(1,len(h))]]
        while P[-1]:
            r=rem(P[-2],P[-1]);P.append([-x for x in r])
        P.pop()
        assert len(P[-1])==1
        plus=[1 if q[-1]>0 else -1 for q in P]
        minus=[v*(-1)**(len(q)-1) for v,q in zip(plus,P)]
        assert variations(minus)-variations(plus)==k
        roots+=k
    x,W=hermegauss(64);W=W/math.sqrt(2*math.pi)
    kernels=0
    for N in range(2,12):
        angles=np.array([2*math.pi*((j+.231*j*j/(N+1))/(N+.231*N*N/(N+1))) for j in range(N)])
        roots0=np.exp(1j*angles)
        c=poly.polyfromroots(roots0)
        for s in [.001,.039,.2,1.3]:
            j=np.arange(N+1)
            M=c*np.exp(2*math.pi**2*s*j*(N-j)/N**2)
            for u in [.13+.02j,2.1-.17j,-1.7+.3j]:
                eps=np.sqrt(s)*x
                direct=sum(Wi*np.exp(-1j*math.pi*(u+dx))*poly.polyval(np.exp(2j*math.pi*(u+dx)/N),c) for dx,Wi in zip(eps,W))
                prediction=np.exp(-math.pi**2*s/2-1j*math.pi*u)*poly.polyval(np.exp(2j*math.pi*u/N),M)
                assert abs(direct-prediction)<1e-10*(1+abs(prediction))
                kernels+=1
    cops=0
    for kset in [(2,), (3,), (2,4), (3,5,2), (7,2,2)]:
        for beta in [F(1,3),F(1),F(2),F(7,2)]:
            v=sum(F(k-1,2) for k in kset)
            j=sum(beta*F(math.comb(k,2),2) for k in kset)
            assert v+j==sum(F(k-1,4)*(2+beta*k) for k in kset)
            cops+=1
    print(json.dumps({'exact_distinct_Hermite_roots':roots,'Gaussian_centered_finite_polynomials':kernels,'multi_cluster_exponent_checks':cops},sort_keys=True))
if __name__=='__main__':main()
