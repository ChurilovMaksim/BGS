#!/usr/bin/env python3
"""Independent high-precision finite tests; these do not prove any large-k limit."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math
from fractions import Fraction as F
import mpmath as mp
import itertools

mp.mp.dps=160

def sinc(t):
    return mp.sin(mp.pi*t)/(mp.pi*t) if t else mp.mpf(1)

def mat(xs,ys):
    return mp.matrix([[sinc(x-y) for y in ys] for x in xs])

def halo_finite():
    cases=0;worst=mp.mpf(0)
    # Test separated, tightly clustered, and nonuniform constellations; no native angles inferred.
    for k in range(1,9):
        for b in (mp.mpf('.1'),mp.mpf('1'),mp.mpf('2.25')):
            for typ in range(3):
                xs=[b*(j+1)/(k+1) if typ==0 else
                    b/2+(mp.mpf(j)-k/2)*mp.mpf('1e-5') if typ==1 else
                    b*(mp.mpf(j+1)/(k+1))**2 for j in range(k)]
                # All are distinct; directly compute Schur complement (not interpolation).
                K=mat(xs,xs)
                for z in (-mp.mpf('.07')*k,mp.mpf('.11')*b,mp.mpf('.92')*b,b+mp.mpf('.07')*k):
                    if z in xs:continue
                    a=mat(xs,[z]); v=1-(a.T*mp.lu_solve(K,a))[0]
                    upper=(mp.pi**k*mp.fprod(abs(z-t) for t in xs)/mp.factorial(k))**2
                    tol=mp.mpf('1e-77')
                    assert -tol <=v<=upper+tol,(k,b,typ,z,v,upper)
                    worst=max(worst,max(mp.mpf(0),v)/upper);cases+=1
    print(f"Reduced-Palm interpolation: {cases} Schur-complement checks at 160 digits, including near-coincident nodes; max exact-bound ratio <=1, observed {float(worst):.8g}.")

def bernoulli_weights(lambdas):
    p=[mp.mpf(1)]
    for v in lambdas:
        p=[p[j]*(1-v) + (p[j-1]*v if j>0 else 0) if j<len(p) else p[j-1]*v
           for j in range(len(p)+1)]
    return p

def formula(k,b):
    return mp.exp(-mp.pi**2*b*b/16)*(2*mp.pi)**(k*(k-1))*b**(k*k)/mp.fprod(mp.factorial(j)**2 for j in range(1,k))*mp.fprod(
        1/(mp.mpf(2*j+1)**2 * mp.binomial(2*j,j)**4) for j in range(k))

def counts(b,order):
    z,w=mp.gauss_quadrature(order,"legendre")
    z=[(v+1)*b/2 for v in z];w=[v*b/2 for v in w]
    A=mp.matrix([[mp.sqrt(w[i]*w[j])*sinc(z[i]-z[j]) for j in range(order)] for i in range(order)])
    lam=list(mp.eigsy(A,eigvals_only=True))
    assert min(lam)>-mp.mpf('1e-125') and max(lam)<1
    return bernoulli_weights([max(v,mp.mpf(0)) for v in lam])

def rare_counts():
    # Integrate the Fredholm kernel by two independent Gauss meshes. Relative
    # comparisons for probabilities far below machine double precision.
    for b in (mp.mpf('.02'),mp.mpf('.6'),mp.mpf('1.5')):
        a=counts(b,18);c=counts(b,24)
        relerr=max(abs(a[k]/c[k]-1) for k in range(2,9))
        # Mesh convergence check, explicitly not a certified infinite-k error.
        assert relerr<mp.mpf('1e-8'),(b,relerr)
        ratios=[c[k]/formula(k,b) for k in (3,5,8)]
        tailratio=sum(c[8:])/c[8]
        assert abs(ratios[-1]-1)<mp.mpf('.12')
        assert tailratio-1<mp.mpf('.00001')
        print(f"b={float(b):g}, 18/24-node max relative difference {float(relerr):.3g}; exact-count/product ratios k=3,5,8: {', '.join(mp.nstr(v,10) for v in ratios)}; tail/point at k=8 {mp.nstr(tailratio,12)}.")

def legendre_checks():
    # Exact Hilbert Gram determinants independently confirm every product normalization.
    for k in range(1,13):
        A=[[F(1,i+j+1) for j in range(k)] for i in range(k)]
        det=F(1)
        for i in range(k):
            pivot=A[i][i];det*=pivot
            for j in range(i+1,k):
                p=A[j][i]/pivot
                for l in range(i+1,k):
                    A[j][l]-=p*A[i][l]
        want=F(1)
        for j in range(k):
            want/= (2*j+1)*math.comb(2*j,j)**2
        assert det==want
    print("Flat Jacobi normalization: 12 exact rational Hilbert determinant checks.")

if __name__=="__main__":
    legendre_checks()
    halo_finite()
    rare_counts()
