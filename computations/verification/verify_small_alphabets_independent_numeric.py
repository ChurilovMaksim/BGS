#!/usr/bin/env python3
"""Independent numerical raw kick block and cyclotomic stripe sanity cases."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np


def main():
    rng=np.random.default_rng(20261228)
    for N in [7,21,35,49]:
        x=np.arange(N); inv=pow(2,-1,N);h=N//7
        z=np.exp(2j*np.pi*((x+inv)%N)/N)
        q=np.angle(z); coeff=(1-np.cos(7*q))*(1+np.cos(q))*(-.6-.8j)/200
        A=np.diag(rng.normal(size=N)).astype(complex);A[x,(x+1)%N]=coeff;A[(x+1)%N,x]=coeff.conj()
        labels=((x-(-inv)-1)%N)//h
        assert np.count_nonzero(np.abs(coeff)<1e-14)==7
        assert np.linalg.norm(A*(labels[:,None]!=labels[None,:]))<1e-13
        for scale in [0,.1,17.4]:
            v,E=np.linalg.eigh(A);U=(E*np.exp(1j*scale*v))@E.conj().T
            D=np.diag(np.exp(2j*np.pi*x*h/N));H=U.conj().T@D@U
            assert np.linalg.norm(H*(labels[:,None]!=labels[None,:]))<1e-12
        assert np.all(labels[(x-4*h)%N]==(labels-4)%7)
        # Independent normalized Hilbert-Schmidt Gram calculation analytically via entries.
        gram=np.array([[1,1/N],[1/N,1]]);b=np.array([1/7,1/N]);dist=1/7-b@np.linalg.solve(gram,b)
        assert abs(dist-6*(N*N-7)/(49*(N*N-1)))<1e-14 and dist+1e-14>=3/28
        print('seven-block',N,'dist2',dist)
    for N in [3,9,15,21,27,45]:
        x=np.arange(N);z=np.exp(2j*np.pi*((x+pow(2,-1,N))%N)/N)
        f=2*z-2*z**7-z**(-8)
        A=np.zeros((N,N),complex);B=A.copy();A[x,(x+1)%N]=f;B[x,(x+1)%N]=f.conj();L=A@B.conj().T-B.conj().T@A
        lam=np.diag(L)-np.roll(np.diag(L),-1)
        assert np.max(abs(lam-(2*f*f-np.roll(f*f,1)-np.roll(f*f,-1))))<1e-10
        sep=np.abs(lam[:,None]-lam[None,:]);np.fill_diagonal(sep,np.inf)
        assert min(abs(f))>1e-9 and sep.min()>1e-9
        print('three-letter',N,'minimum f/separation',float(min(abs(f))),float(sep.min()))
    for K in (5,9):
        d=6 if K==5 else -8
        for N in (3*K,5*K,7*K):
            assert abs(np.cos(2*np.pi/N)-np.cos(2*np.pi*d/N))>1e-8
    print('independent finite small alphabet numeric PASS; exact all-N theorem relies on analytic/cyclotomic proof')
if __name__=='__main__':main()
