"""Finite exact convolution and recurrence checks, plus direct native branch diagnostic."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction
from itertools import product
from math import gcd, ceil, log
from collections import Counter

import numpy as np
from scipy.linalg import expm


def centered(x,h):
    return (x+h//2)%h-h//2


def recurrence():
    cases=0
    for h in (3,5,7,9,11,15,21,35,41,49,63,81,123,169,243):
        B=ceil(8*log(2*h))
        assert gcd(4,h)==1
        for a,b in product(range(h),repeat=2):
            if a==b==0:continue
            u,v=centered(b,h),centered(4*a+3*b,h)
            assert u or v
            # Integer quadratic norm excludes every nonzero stable rational slope.
            assert v*v-6*u*v+u*u
            seen=False
            for _ in range(B):
                if 16*abs(u)>=h:seen=True;break
                u,v=v,centered(6*v-u,h)
            assert seen
            cases+=1
    print(f"PASS {cases} nonzero characters with exact finite-length no-wrap escape.")


def exact_convolution():
    for N,K in ((9,3),(15,3),(21,7),(27,9),(35,5),(21,21)):
        h=N//K; b=h-1; counts={(0,0):1}
        d=48
        for j in range(d):
            out=Counter()
            for (x,y),w in counts.items():
                for u,e in product(range(K),(0,1)):
                    m=(b+h*u+e)%N
                    out[( (3*x+4*y)%N, (2*x+3*y+m)%N )]+=w
            counts=out
        total=(2*K)**d
        assert sum(counts.values())==total
        table=np.array([[float(Fraction(counts[x,y],total)) for y in range(N)] for x in range(N)])
        actual=np.fft.fft2(table)
        # Compare Fourier inversion to the literal product of per-date mark factors.
        vec=(0,1); expected=np.ones((N,N),complex)
        ix,iy=np.meshgrid(np.arange(N),np.arange(N),indexing='ij')
        for _ in range(d):
            s=ix*vec[0]+iy*vec[1]
            high=(s%K==0)
            expected*=high*np.exp(-2j*np.pi*b*s/N)*(1+np.exp(-2j*np.pi*s/N))/2
            vec=((3*vec[0]+4*vec[1])%N,(2*vec[0]+3*vec[1])%N)
        assert np.max(abs(actual-expected))<1e-12
        if h==1:assert all(w*N*N==total for w in counts.values())
        else:
            assert max(abs(table*N*N-1).ravel())<1  # positive all-target finite example
        assert abs(actual[0,0]-1)<1e-12
        print(f"PASS integer closure convolution N={N}, K={K}, carry seam b={b}, exact high kill, full Fourier product.")


def actual_branch():
    N,K=9,3;h=N//K; b0,b1,b2=h-1,h-1,1
    x=np.arange(N); inv8=pow(8,-1,N);v=pow(2,-1,N)
    phase=lambda a:np.exp(2j*np.pi*(a%N)/N)
    r=lambda y:(1-phase(7*y).real)*(1+phase(y).real)
    A=np.diag(phase(7*x).real+r(x)/10+r(x)*phase(x).imag/100-.1).astype(complex)
    forward=(-3-4j)*r(x+v)/1000
    A[x,(x+1)%N]=forward;A[(x+1)%N,x]=forward.conjugate()
    M=phase(-inv8*(3*x[:,None]**2-2*x[:,None]*x+3*x**2))/np.sqrt(N)
    U=expm(1j*2.7*A)@M
    rng=np.random.default_rng(4137)
    Y=rng.normal(size=N)+1j*rng.normal(size=N);Y/=np.linalg.norm(Y)
    for c in ((0,0,0),(1,2,1)):
        lowweights=np.exp(1j*rng.normal(size=(3,2)))
        def P(j):
            return np.diag((x%K==c[j]).astype(float))
        def actual(j,m):
            b=(b0,b1,b2)[j]+m
            return np.diag(phase(b*x))@P(j)@U
        expect=[]
        for j in range(3):
            # Direct high×bit sum, with seam unreduced and all character weights.
            got=np.zeros((N,N),complex)
            for u,bit in product(range(K),(0,1)):
                b=(b0,b1,b2)[j]+h*u+bit
                got+=lowweights[j,bit]*phase(-h*c[j]*u)*np.diag(phase(b*x))@U/(2*K)
            want=sum(lowweights[j,b]*actual(j,b) for b in (0,1))/2
            assert np.max(abs(got-want))<1e-12
            expect.append(got)
        got=expect[2]@expect[1]@expect[0]@Y
        losses={}
        for bits in product(range(2),repeat=3):
            v0=actual(2,bits[2])@actual(1,bits[1])@actual(0,bits[0])@Y
            losses[bits]=1-np.linalg.norm(v0)**2
        assert 1-np.linalg.norm(got)**2>=sum(losses.values())/8-1e-11
        yy=U@Y
        T0=U@np.diag(phase(b0*x));T0p=U@np.diag(phase((b0+1)*x));T1=U@np.diag(phase(b1*x))
        defs=[np.linalg.norm(yy-P(0)@yy)**2,np.linalg.norm(yy-T0.conj().T@P(1)@T0@yy)**2,
              np.linalg.norm(yy-(T1@T0).conj().T@P(2)@(T1@T0)@yy)**2,
              np.linalg.norm(yy-T0p.conj().T@P(1)@T0p@yy)**2]
        assert sum(defs)<=6*losses[0,0,0]+2*losses[1,0,0]+1e-11
    print("PASS two arbitrary affine calendars, complex bit weights, closure seam and actual native four-branch loss comparison.")


if __name__=="__main__":
    recurrence();exact_convolution();actual_branch()
    print("Scope: finite arithmetic/actual matrix kernels, not proof of the BGS limit.")
