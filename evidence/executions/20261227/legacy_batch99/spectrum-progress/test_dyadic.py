if not __debug__:
    raise RuntimeError('Verification requires assertions; run without -O')
import os
os.environ['BGS_BLAS_THREADS']='1'
import rest_dyadic as r
import numpy as np
from fractions import Fraction as F
from itertools import product
from random import Random
from flint import arb
RNG=Random(31)
ncheck=0
def ck(x):
    global ncheck
    if not x: raise RuntimeError(ncheck)
    ncheck+=1
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def mm(A,B):
    d=len(A)
    return [[sumc(mul(A[i][k],B[k][j]) for k in range(d)) for j in range(d)] for i in range(d)]
def sumc(X):
    s=(F(0),F(0))
    for x in X:s=add(s,x)
    return s
def fro2(A):return sum(x*x+y*y for row in A for x,y in row)
def arbq(x):return arb(x.numerator)/arb(x.denominator)
def floatq(A):return [[(F.from_float(float(x.real)),F.from_float(float(x.imag))) for x in row] for row in A]
# Choose nonnormal complex rational dyadic inputs and compare actual errors
# in matrix entries against exact rational products, not numeric eigs.
for d in range(2,7):
    for trial in range(18):
        A=np.array([[complex(RNG.randint(-16,16)/64,RNG.randint(-16,16)/64) for j in range(d)] for i in range(d)],dtype=np.complex128)
        Q=floatq(A); M=A.copy(); e=arb(0); anchors={}; f,s=r.norms(M)
        for k in (1,2,4,8,16):
            ck(f*f>=arbq(fro2(floatq(M))))
            # spectral upper bound verified against many exact rational vector actions
            for _ in range(4):
                x=[(F(RNG.randint(-4,4),4),F(RNG.randint(-4,4),4)) for j in range(d)]
                n=sum(a*a+b*b for a,b in x)
                y=[sumc(mul(a,b) for a,b in zip(row,x)) for row in floatq(M)]
                out=sum(a*a+b*b for a,b in y)
                ck(s*s*arbq(n)>=arbq(out))
            err=[[add(a,(-b[0],-b[1])) for a,b in zip(row,qrow)] for row,qrow in zip(floatq(M),Q)]
            # exact e=0 initial equality handled explicitly
            if fro2(err)==0:ck(e>=0)
            else:ck(e*e>=arbq(fro2(err)))
            anchors[k]=s+e
            N=r.inferred(anchors,k)
            # test all dyadic and inferred norms against a column action of exact power.
            test=(F(1),F(0))
            qbase=floatq(A)
            P=[[(F(int(i==j)),F(0)) for j in range(d)] for i in range(d)]
            for j in range(k+1):
                out=sum(P[i][0][0]**2+P[i][0][1]**2 for i in range(d))
                if j==0:ck(N[j]==1)
                else:ck(N[j]*N[j]>=arbq(out))
                P=mm(P,qbase)
            if k==16:break
            e=2*s*e+e**2+arb(2).sqrt()*r.gamma(2*d+2)*f**2+arb(64)*d*d*r.TINY
            M=M@M;Q=mm(Q,Q);f,s=r.norms(M)
# Test radius Frobenius exact dyadic radii and finite synthetic contour
for d in range(2,7):
    X=np.array([[RNG.randint(0,10)/2**30 for j in range(d)] for i in range(d)],dtype=np.float64)
    val=sum(F.from_float(float(a))**2 for a in X.flat)
    ck(r.radius_frob(X)**2>=arbq(val))
print(ncheck,'exact rational dyadic error, vector, and radius guards passed')
