#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import json
import numpy as np
from scipy.integrate import quad

def exact_sums():
    tests=0
    for M in range(0,51):
        s=sum(Q(2*m+1,2**m) for m in range(M+1))
        assert s+Q(2*M+5,2**M)==6
        s2=sum(Q(1,2**max(j,l)) for l in range(M+1) for j in range(M+1))
        assert s2==s
        tests+=(M+1)**2+1
        for L in range(M+1):
            partial=sum(Q(2*m+1,2**m) for m in range(L,M+1))
            assert partial<=Q(4*L+6,2**L)
            tests+=1
    return tests

def trnorm(H):
    return float(np.sum(np.linalg.svd(H,compute_uv=False)))

def fixture(n,seed):
    rng=np.random.default_rng(seed)
    H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    H=(H+H.conj().T)/np.sqrt(n)
    t=np.linspace(-n/2,n/2,n,endpoint=False)
    if seed%2:
        t[1]=t[0]
    max_decomp=max_det=0.
    tests=0
    for X in (.0,.19,.57,.99):
        tX=(t-n*X+n/2)%n-n/2
        lab=np.array([0 if abs(x)<1 else 1+int(np.floor(np.log2(abs(x)))) for x in tX])
        for z in (.6,1.3,2.1):
            r=1/(n*(np.exp(2j*np.pi*tX/n)-1)-z)
            D=(r[:,None]*H)*r[None,:]
            masklist=[np.where(lab==j)[0] for j in sorted(set(lab))]
            R=np.zeros_like(D); sum_trace=0.
            for x in masklist:
                for y in masklist:
                    Z=D[np.ix_(x,y)]
                    R[np.ix_(x,y)]=Z
                    assert trnorm(Z)<=np.sqrt(min(len(x),len(y)))*np.linalg.norm(Z,'fro')+1e-10
                    sum_trace+=trnorm(Z)
                    tests+=1
            err=np.linalg.norm(R-D,'fro')
            max_decomp=max(max_decomp,float(err))
            assert err<1e-12
            assert trnorm(D)<=sum_trace+1e-10
        a=n*(np.exp(2j*np.pi*tX/n)-1)
        v1=-quad(lambda z:float(np.real(np.sum(1/(a-z)))),.6,2.1)[0]
        v2=-quad(lambda z:float(np.imag(np.sum(1/(a-z)))),.6,2.1)[0]
        # Compare as an exponential; not an uncontrolled complex-log branch.
        ratio=np.prod((a-2.1)/(a-.6))
        err=abs(np.exp(v1+1j*v2)/ratio-1)
        max_det=max(max_det,float(err))
        assert err<1e-10
    return tests,max_decomp,max_det

def main():
    e=exact_sums()
    rows=[fixture(n,100*n+i) for n in (5,9,17,25) for i in range(4)]
    print(json.dumps(dict(status='PASS',scope='exact dyadic summation and finite matrix block/radial determinant fixtures, not a native asymptotic',
      exact_dyadic_controls=e,matrix_blocks=sum(r[0] for r in rows),
      max_block_decomposition_error=max(r[1] for r in rows),
      max_radial_determinant_ratio_error=max(r[2] for r in rows))))
if __name__=='__main__':main()
