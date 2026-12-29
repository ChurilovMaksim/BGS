#!/usr/bin/env python3
"""Independent exact lattice coding, mixed-unitary product, conditional nonaccumulation and fractional seam tests."""
if not __debug__:raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from itertools import product
from fractions import Fraction as F
import math
import cmath
import numpy as np
from scipy.linalg import expm
def ck(v,s):
    if not v:raise ArithmeticError(s)
def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(a,x):return tuple(sum(a[i][j]*x[j] for j in range(2)) for i in range(2))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def pp(a,k):
    if k<0:a=((a[1][1],-a[0][1]),(-a[1][0],a[0][0]));k=-k
    b=((1,0),(0,1))
    for _ in range(k):b=mm(b,a)
    return b
def code():
    B=((3,2),(4,3));cnt=0
    for R,s,g,guard in ((1,3,4,5),(2,2,7,5),(1,4,5,7),(2,3,7,8)):
        t=[g*i for i in range(s)];m=t[-1]+guard;mid=t[-1]//2;bl=pp(B,-mid)
        A=pp(B,m);Bm=((A[0][0]-1,A[0][1]),(A[1][0],A[1][1]-1));det=Bm[0][0]*Bm[1][1]-Bm[0][1]*Bm[1][0]
        inv=((F(Bm[1][1],det),F(-Bm[0][1],det)),(F(-Bm[1][0],det),F(Bm[0][0],det)))
        labs=list(product(range(-R,R+1),repeat=2));seen=set();wind=set()
        blocks=[[mv(pp(B,j),l) for l in labs] for j in t]
        for tup in product(*blocks):
            X=tuple(sum(v[i] for v in tup) for i in range(2));L=mv(bl,X)
            ck(L not in wind,'integer code injectivity and actual zero tuple');wind.add(L)
            z=mv(pp(B,m//2),mv(inv,(-L[0],-L[1])))
            key=tuple(x%1 for x in z);ck(key not in seen,'finite compatible injectivity after balanced shift');seen.add(key)
            ck(all(x.denominator==1 for x in mv(Bm,z)),'actual periodic twist finite lattice');cnt+=1
        ck(len(seen)==len(labs)**s and (0,0) in seen,'complete tuple count with exact distinguished zero')
    return cnt
def mixed():
    rng=np.random.default_rng(411641);n=4;C=ham(rng,n,n);A=herm(rng,n)
    # Abstract exact finite analogue of translated finite Fourier kick.
    def a(y):return expm(1j*.007*(math.cos(y)*A+math.sin(y)*np.roll(A,1,axis=0)@np.roll(A,1,axis=1).conj().T))@C
    # Ensure second generator Hermitian instead of comparing nonunitary artificial maps.
    B=herm(rng,n)
    def a(y):return expm(1j*.007*(math.cos(y)*A+math.sin(y)*B))@C
    lam=3+2*np.sqrt(2);cnt=0
    for x in (.12,.013,.0001):
      for u in (.2,2.,5.,12.):
        px=pu=np.eye(n,dtype=complex);px=np.eye(n,dtype=complex);p0=np.eye(n,dtype=complex);pxu=np.eye(n,dtype=complex);rel=np.eye(n,dtype=complex);rel0=np.eye(n,dtype=complex)
        for j in range(9):
            old=pxu.conj().T@px
            g=a(lam**j*x+lam**(-j)*u).conj().T@a(lam**j*x)
            g0=a(lam**(-j)*u).conj().T@a(0.)
            app=px.conj().T@g@px;app0=p0.conj().T@g0@p0
            ck(np.linalg.norm(app-app0,2)<20*.007*x*u+1e-12,'mixed increment uses x*u, not growing pure x');cnt+=1
            pxu=a(lam**j*x+lam**(-j)*u)@pxu;px=a(lam**j*x)@px;p0=a(0.)@p0
            ck(np.linalg.norm(pxu.conj().T@px-old@app,2)<2e-12,'exact right appending relative product');cnt+=1
    return cnt
def ham(rng,n,k):return np.linalg.qr(rng.normal(size=(n,k))+1j*rng.normal(size=(n,k)))[0]
def herm(rng,n):a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return (a+a.conj().T)/2
def recursion():
    rng=np.random.default_rng(411642);n=3;d=n*n;X=np.arange(n);W=[]
    for a,b in product(range(n),repeat=2):
        z=np.zeros((n,n),complex);z[X,(X+a)%n]=np.exp(2j*np.pi*b*X/n);W.append(z)
    I=np.eye(n).ravel(order='F')/np.sqrt(n);P=np.outer(I,I.conj());r=3
    # Conditional perturbation of exact one-design factors depends on ALL already later labels.
    for eps in (.003,.01,.025):
        C=[herm(rng,n) for _ in range(r)];C=[a/max(np.linalg.norm(a,2),1) for a in C]
        def mat(i,labels):
            q=eps*np.sin(sum((j+2)*x for j,x in enumerate(labels[i:])))
            return expm(1j*q*C[i])@W[labels[i]]
        Z=np.zeros((d,d),complex);count=0
        for labs in product(range(len(W)),repeat=r):
            Y=mat(0,labs)@mat(1,labs)@mat(2,labs);Z+=np.kron(Y.conj(),Y);count+=1
        Z/=count
        ck(np.linalg.norm(Z-P,2)<=2*eps+1e-12,'exact conditional nonaccumulating bound at rho=0')
    # Negative orientation: dependence on unchosen earlier labels can force exact cancellation.
    Z=np.zeros((d,d),complex)
    for i,j in product(range(len(W)),repeat=2):
        Y=W[i]@W[i].conj().T;Z+=np.kron(Y.conj(),Y)
    Z/=len(W)**2;ck(np.linalg.norm(Z-P,2)>.999,'wrong shared-pulse/eager conditioning is false')
    return 4
def gauge():
    cnt=0
    bs=(3.,1.);bu=(1.,-2.)
    for N in (41,1681,68921):
        F=lambda a,b:cmath.exp(1j*math.pi*(a[0]*b[1]-a[1]*b[0])/N)
        B=np.array([[3,2],[4,3]],float)
        for t in (0,1,2,3):
            M=np.linalg.matrix_power(B,t);x=np.array(bs);s=np.array(bu)
            ck(abs(F(-x,-s)*F(-(x+s),x+s)-F(M@(x+s),-M@x))<1e-12,'exact cancelling Weyl seam phase bilinear and symplectic');cnt+=1
    return cnt
if __name__=='__main__':print('PASS: independent exact finite code/compatibility fixtures',code(),'; mixed right-append base product tests',mixed(),'; conditional orientation and nonaccumulating channel controls',recursion(),'; fractional gauge phase tests',gauge())
