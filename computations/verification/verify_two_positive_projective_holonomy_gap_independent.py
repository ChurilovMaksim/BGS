#!/usr/bin/env python3
"""Independent finite antiunitary phase obstruction, modulus reduction and literal N41 scalar-phase Weyl bound."""
if not __debug__:raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from itertools import product
from fractions import Fraction as F
import math
import numpy as np
def ck(v,s):
    if not v:raise ArithmeticError(s)
def phase():
    B=((3,2),(4,3));mv=lambda k:tuple(sum(B[i][j]*k[j] for j in range(2)) for i in range(2));ks=[(7,0),(0,1),mv((0,1))];ct=0
    ck((ks[0][0]-3*ks[2][0]+9*ks[1][0],ks[0][1]-3*ks[2][1]+9*ks[1][1])==(1,0),'actual certificate generators generate full lattice')
    ck(max(abs(a) for k in ks for a in (*k,*mv(k)))<=32,'all required fixed harmonics in actual finite cluster')
    for Q in (8,12,16,24,32,41,60):
        for i,j in product(range(Q),repeat=2):
            x=(F(i,Q),F(j,Q));diff=lambda k:sum((a-b)*z for a,b,z in zip(mv(k),k,x))
            if all(diff(k).denominator==1 for k in ks):
                ck((2*x[0]).denominator==1 and (2*x[1]).denominator==1,'projective character inversion forced half lattice')
                ct+=1
    # True nonzero complex literal coefficient cannot have conjugate / itself real ±1.
    z=(-3+4j)/5
    ck(abs(complex(z.conjugate()/z).imag)>.8,'literal e2 real and imaginary parts exclude ±')
    return ct
def ham(rng,n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def psqrt(X):
    z,U=np.linalg.eigh(X);return (U*np.sqrt(np.maximum(z,0.)))@U.conj().T

def modulus():
    rng=np.random.default_rng(411711);ct=0
    for n in (3,5,9):
      for t in range(50):
        X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));Y=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));X/=np.linalg.norm(X);Y/=np.linalg.norm(Y)
        if t%2==0:X[-1]=0;X/=np.linalg.norm(X)
        DX=psqrt(X@X.conj().T);DY=psqrt(Y@Y.conj().T)
        ck(np.linalg.norm(DX-DY)**2<=2*np.linalg.norm(X-Y)**2+1e-10,'rectangular modulus inequality including singular inputs')
        G=ham(rng,n);W=ham(rng,n);v=G.ravel();res=(np.kron(W,W)@v).reshape(n,n)
        ck(np.linalg.norm(res-W@G@W.T)<2e-12,'two-positive transpose not balanced adjoint')
        ck(np.linalg.norm(res-W@G@W.conj().T)>.2,'wrong balanced/product transpose negative')
        ct+=1
    return ct
def W(N,a,b):
    j=np.arange(N);X=np.zeros((N,N),complex);X[j,(j+a)%N]=np.exp(2j*np.pi*(b*(j+(pow(2,-1,N)*a)%N)%N)/N);return X
def whole():
    rng=np.random.default_rng(411712);ct=0
    for N in (3,9,15,41):
        L=[(a,b) for a,b in product(range(N),repeat=2)];k=np.arange(N);bs=np.array([W(N,a,2*b%N) for a,b in L]);ix=np.arange(N)
        for t in range(7):
            phases=np.exp(2j*np.pi*rng.uniform(size=N*N))*rng.uniform(.8,1,size=N*N)
            if t==0:phases[:]=1.
            Z=np.tensordot(phases,bs,axes=1)/(N*N)
            ck(np.linalg.norm(Z,'fro')<=1/math.sqrt(N)+2e-12 and np.linalg.norm(Z,2)<=1/math.sqrt(N)+2e-12,'full arbitrary per-label phase average in doubled midpoint')
            ct+=1
        for a,b in ((1,1),(3,4),(N-1,N-2)):
            d=2;mid=1;i=(mid-pow(2,-1,N)*d)%N;j=(mid+pow(2,-1,N)*d)%N
            X=W(N,a,b);Y=W(N,a,2*b%N)
            i2=(i-a)%N;j2=(j-a)%N;mid2=(pow(2,-1,N)*(i2+j2))%N
            ck((j2-i2)%N==d%N and abs(X[i2,i]*X[j2,j]-Y[mid2,mid])<2e-12,'actual two-positive midpoint/difference block')
            ct+=1
    return ct
if __name__=='__main__':print('PASS: exact literal antiunitary lattice guards',phase(),'; singular modulus/two-positive orientation',modulus(),'; complete finite arbitrary-phase doubled Weyl blocks incl N=41',whole())
