#!/usr/bin/env python3
"""Independent odd-composite actual finite Weyl/comb chart, metaplectic shear, exact relative closing lattice."""
if not __debug__:raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from fractions import Fraction as F
from itertools import product
import math
import numpy as np
from scipy.linalg import expm
def ck(v,s):
    if not v:raise ArithmeticError(s)
def mm(A,C):return tuple(tuple(sum(A[i][k]*C[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(A,x):return tuple(sum(A[i][j]*x[j] for j in range(2)) for i in range(2))
def pw(A,t):
    C=((1,0),(0,1))
    for _ in range(t):C=mm(C,A)
    return C
def tr(A):return ((A[0][0],A[1][0]),(A[0][1],A[1][1]))
def inv(A):return ((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def J(a):return (a[1],-a[0])
def frac(A):
    a,b=A[0];c,d=A[1];det=a*d-b*c
    return ((F(d,det),F(-b,det)),(F(-c,det),F(a,det)))
def e(t):return np.exp(2j*np.pi*t)
def E(N,n,xi=(0.,0.)):
    k,c=n;j=np.arange(N);z=j+c;W=np.zeros((N,N),complex)
    W[j,z%N]=e(k*(j+xi[1]+c/2)/N-xi[0]*(z//N))
    return W
def physical():
    rng=np.random.default_rng(411705);ncheck=0
    for N in (9,15,21,25,45,77):
        j=np.arange(N);F0=e(-j[:,None]*j[None,:]/N)/np.sqrt(N)
        for a,b in ((2,2),(4,2),(2,6)):
            lower=lambda t:np.diag(e(t*j*j/(2*N)))
            M=F0@lower(-a)@F0.conj().T@lower(b)
            L=((1+a*b,a),(b,1));B=tr(inv(L))
            ck(np.linalg.norm(M@M.conj().T-np.eye(N),2)<1e-11,'even shear composition genuine unitary even composite with odd N')
            for n in ((0,1),(1,0),(2,-3),(-7,6),(N+3,-2*N+1)):
                w=E(N,n);target=E(N,mv(B,n))
                ck(np.linalg.norm(M@w@M.conj().T-target)<2e-10,'actual plane ordinary Weyl covariance not primitive modulus inverse')
                for k in ((1,1),(-2,3)):
                    ck(np.linalg.norm(w@E(N,k)-e(-(n[0]*k[1]-n[1]*k[0])/(2*N))*E(N,(n[0]+k[0],n[1]+k[1])))<2e-11,'ordinary unwrapped half-shift phase') ;ncheck+=1
                for xi in ((.17,-.318),(1.2,-2.61),(-.49,.42)):
                    T=np.diag(e(-xi[0]*(j+xi[1]/2)/N));phase=e(-dot(xi,J(n))/N)
                    ck(np.linalg.norm(T.conj().T@E(N,n,xi)@T-phase*w)<2e-11,'exact fractional comb chart, multiple wraps and affine representative');ncheck+=1
                k=(2,-3);u=e(-dot((.37,.11),J(k))/N)
                ck(abs(np.trace(E(N,k,(.37,.11))))<2e-12,'nonidentity ordinary Weyl trace zero')
    return ncheck
def relift():
    rng=np.random.default_rng(411706);ct=0
    for a,b in ((2,2),(4,2),(2,6),(10,4)):
        B=tr(inv(((1+a*b,a),(b,1))))
        for m in (1,2,7,9):
            P=pw(B,m);F0=((P[0][0]-1,P[0][1]),(P[1][0],P[1][1]-1));fi=frac(F0);ft=tr(F0);fti=frac(ft)
            for N in (9,15,45,77):
              for _ in range(23):
                h=tuple(int(x) for x in rng.integers(-20,21,size=2));z=tuple(int(x) for x in rng.integers(-2,3,size=2))
                r=tuple(a+b for a,b in zip(J(h),mv(ft,z)))
                for t in (r,(r[0]+1,r[1])):
                    freq=tuple(x-y for x,y in zip(t,J(h)));ker=mv(fti,freq);allowed=all(x.denominator==1 for x in ker)
                    size=tuple(x+y for x,y in zip(h,J(t)));shift=mv(fi,tuple(-x for x in size));lift=all(x.denominator==1 for x in shift)
                    ck(allowed==lift,'actual character exact annihilator iff unique integer closing relift')
                    if lift:ck(mv(F0,shift)==tuple(-x for x in size),'unwrapped restored closing impulse NJr')
                    ct+=1
    return ct
if __name__=='__main__':print('PASS: independent actual odd-composite comb/metaplectic/half-phase tests',physical(),'; exact general integer Fourier closure controls',relift(),'; no scalar BGS inference')
