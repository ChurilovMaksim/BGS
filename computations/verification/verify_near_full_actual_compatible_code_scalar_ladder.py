#!/usr/bin/env python3
"""Finite exact balanced code geometry and unnormalized conditional scalar-integral exercises."""
if not __debug__:raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from fractions import Fraction as F
from collections import Counter
from itertools import product
import math
import numpy as np
B=((3,2),(4,3))
def ck(v,s):
    if not v:raise ArithmeticError(s)
def mm(A,C):return tuple(tuple(sum(A[i][k]*C[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(A,x):return tuple(sum(A[i][j]*x[j] for j in range(2)) for i in range(2))
def powb(t):
    M=B if t>=0 else ((3,-2),(-4,3));A=((1,0),(0,1))
    for _ in range(abs(t)):A=mm(A,M)
    return A
def inv(A):
    a,b=A[0];c,d=A[1];det=a*d-b*c
    return ((F(d,det),F(-b,det)),(F(-c,det),F(a,det)))
def code():
    ct=0
    # True finite compatible grid arithmetic, odd and even; a scaled finite code rather than an asymptotic test.
    for m,R,g,s in ((17,1,5,3),(18,1,6,3),(25,1,5,4),(24,2,7,3)):
        t=[g*i for i in range(s)];j0=t[-1]//2;j=m//2;Bm=powb(m);D=((Bm[0][0]-1,Bm[0][1]),(Bm[1][0],Bm[1][1]-1));di=inv(D)
        M=mm(powb(j),di);M=tuple(tuple(-a for a in row) for row in M);det=D[0][0]*D[1][1]-D[0][1]*D[1][0]
        ck(abs(M[0][0]*M[1][1]-M[0][1]*M[1][0])==F(1,abs(det)),'balanced true affine parallelogram determinant at odd/even')
        L=list(product(range(-R,R+1),repeat=2));lookup={}
        for d in t:
            lookup[d]={l:mv(mm(M,powb(d-j0)),l) for l in L}
        seen=set();points={}
        for ls in product(L,repeat=s):
            x=[lookup[d][l] for d,l in zip(t,ls)];z=tuple(sum(h[i] for h in x)%1 for i in range(2))
            ck(z not in seen and all(a.denominator==1 for a in mv(D,z)),'injective exact actual compatible tuple')
            seen.add(z);points[ls]=z;ct+=1
        ck(len(seen)==(2*R+1)**(2*s) and points[((0,0),)*s]==(0,0),'actual uniform conditional cardinal and unique zero')
        k=0
        for others in list(product(L,repeat=s-1))[:13]:
            eta=tuple(sum(lookup[d][l][i] for d,l in zip(t[1:],others))%1 for i in range(2))
            for l in L:
                z=tuple((eta[i]+lookup[t[0]][l][i])%1 for i in range(2))
                ck(z==points[(l,)+others],'condition all other pulse coordinates and same actual shifted compatible field')
                texp=j-j0+t[0];eta2=mv(powb(j-texp),eta);mid=mv(M,l)
                ck(tuple((eta2[i]+mid[i])%1 for i in range(2))==tuple(a%1 for a in mv(powb(j-texp),z)),'exact signed cyclic reroot to local square');ct+=1
    return ct
def conditioning():
    rng=np.random.default_rng(411741);cnt=0
    for p,s in ((3,2),(5,3),(7,3),(5,4)):
        words=list(product(range(p),repeat=s));Y=np.array([rng.uniform() for _ in words]);W=Y**2
        # The inequality is homogeneous in M_r; conditional zero-moment cannot create invalid division.
        Y=np.reshape(Y,(p,)*s);Y.flat[:p]=0
        for r in (1,1.3,2,3,7):
            A=abs(Y)**(2*r);B1=abs(Y)**(2*r+2)
            for i in range(s):
                a=A.mean(axis=i);b=B1.mean(axis=i);ratio=np.divide(b,a,out=np.zeros_like(b),where=a>0);mx=ratio.max()
                ck(B1.mean()<=mx*A.mean()+1e-14,'average actual conditional pair not mean ratio with arbitrary denominators')
                e=A*(Y>.6);p0=e.mean(axis=i);tau=np.divide(p0,a,out=np.zeros_like(a),where=a>0).max()
                ck(e.mean()<=tau*A.mean()+1e-14,'unconditional tilted numerator obtained before dividing');cnt+=1
        ev=np.array([sum(w)%p==0 for w in words]).reshape((p,)*s)
        ck(abs(ev.mean()-1/p)<1e-12 and max(np.max(abs(ev.mean(axis=i)-1/p)) for i in range(s))<1e-12 and ev.mean()>(1/p)**s,'wrong product of conditional rare-event gains fails');cnt+=1
    return cnt
if __name__=='__main__':print('PASS: exact distinct actual-grid code and conditional signed-reroot arithmetic',code(),'; true same-law conditional moment and wrong product-gain guards',conditioning())
