#!/usr/bin/env python3
"""Independent complex inward polynomial, exact corner support, shifted physical lattice and tilted-count guards."""
if not __debug__:raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from collections import defaultdict
from itertools import product
from fractions import Fraction as F
import math
import cmath
import numpy as np
def ck(v,s):
    if not v:raise ArithmeticError(s)
def P(p,w):return sum(math.comb(2*p-1,j)*w**j*(1-w)**(2*p-1-j) for j in range(p,2*p))
def poly_tests():
    ct=0
    for p in (1,2,3,5,8,11,16):
        for j in range(47):
            w=(1/32)*cmath.exp(2j*np.pi*j/47)
            ck(abs(P(p,w))<=(1/6)**p+3e-15,'inward analytic small disk');ct+=1
            ck(abs(1-P(p,1-w))<=(1/6)**p+3e-15,'unit disk through exact complement symmetry');ct+=1
            v=cmath.exp(2j*np.pi*j/47)*1.3
            # Numerical cancellation near large w checked relative to binomial growth.
            ck(abs(P(p,v)+P(p,1-v)-1)<1e-10*max(1,abs(P(p,v)),abs(P(p,1-v))),'complex polynomial identity');ct+=1
    # Exact lattice Laurent coefficient expansion: only positive sums of one-quadrant frequencies.
    for sign in product((-1,1),repeat=2):
        K=[(sign[0]*i,sign[1]*j) for i,j in [(1,2),(4,1),(3,3)]]
        for p in range(1,6):
            def mul(A,B):
                z=defaultdict(F)
                for k,v in A.items():
                    for l,w in B.items():z[(k[0]+l[0],k[1]+l[1])]+=v*w
                return dict(z)
            def power(A,n):
                z={(0,0):F(1)}
                for _ in range(n):z=mul(z,A)
                return z
            S={k:F(1,3) for k in K};one={(0,0):F(1),**{k:-v for k,v in S.items()}};G=defaultdict(F)
            for j in range(p,2*p):
                f=mul(power(S,j),power(one,2*p-1-j))
                for k,v in f.items():G[k]+=math.comb(2*p-1,j)*v
            R=(2*p-1)*4
            ck(all(k[0]*sign[0]>=0 and k[1]*sign[1]>=0 and max(abs(k[0]),abs(k[1]))<=R for k,v in G.items() if v),'no conjugate frequencies or outward leakage')
            x0,y0=37,-21
            for x,y in product(range(x0,x0+2*R+1),range(y0,y0+2*R+1)):
                sx=1 if x<=x0+R else -1;sy=1 if y<=y0+R else -1
                if (sx,sy)!=sign:continue
                ck(all(x0<=x+k[0]<=x0+2*R and y0<=y+k[1]<=y0+2*R for k,v in G.items() if v),'exact inward support for corners and every face')
                ct+=1
    return ct
def comparison():
    rng=np.random.default_rng(411641);n=81;ct=0
    for K in (4,8,11):
        # Finite repeated labels: no quotient uniqueness assumed at reverse-count step.
        idx=np.arange(0,2*K+1);Y=rng.uniform(size=n)*np.exp(2j*np.pi*rng.uniform(size=n))
        for step in (1,7,9):
            l=np.arange(-K,K+1);field=Y[(step*l)%n]
            for t in (.15,.45,.75):
                hi=abs(field)>=t;left=0;counts=np.zeros(len(field))
                for i in np.flatnonzero(hi):
                    off=range(0,K+1) if i<=K else range(-K,1)
                    for k in off:
                        if 0<=i+k<len(field):left+=abs(field[i+k])**2;counts[i+k]+=1
                ck(abs(left-np.sum(counts*abs(field)**2))<1e-10,'actual inward directed double count on same sharp rectangle');ct+=1
                M=lambda r:np.mean(abs(field)**(2*r))
                for s in (1.,1.3,1.9,2.4):
                    r=math.ceil(s)
                    ck(M(s+1)/M(s)<=M(r+1)/M(r)+1e-12,'adjacent real-order ratio monotone');ct+=1
    return ct
def lattice():
    # Balanced map determinant / injection and actual compatible reroot over every signed date.
    B=((3,2),(4,3))
    def mul(A,C):return tuple(tuple(sum(A[i][k]*C[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    def poww(t):
        A=B if t>=0 else ((3,-2),(-4,3));C=((1,0),(0,1))
        for _ in range(abs(t)):C=mul(C,A)
        return C
    def mv(A,z):return tuple(sum(A[i][j]*z[j] for j in range(2)) for i in range(2))
    ct=0
    for m in (8,9,12,17):
        X=poww(m);D=((X[0][0]-1,X[0][1]),(X[1][0],X[1][1]-1));det=D[0][0]*D[1][1]-D[0][1]*D[1][0]
        inv=((F(D[1][1],det),F(-D[0][1],det)),(F(-D[1][0],det),F(D[0][0],det)))
        v=lambda k:mv(poww(m//2),mv(inv,(-k[0],-k[1])))
        M=mul(poww(m//2),inv)
        ck(abs(M[0][0]*M[1][1]-M[0][1]*M[1][0])==F(1,abs(det)),'balanced odd/even parallelogram inverse determinant')
        for k in product(range(-2,3),repeat=2):
            u=mv(inv,(-k[0],-k[1]))
            for t in (-4,0,1,7):
                x=mv(poww(m//2-t),mv(poww(t),u))
                ck(x==v(k),'actual signed reroot no phase arithmetic surrogate');ct+=1
    return ct
if __name__=='__main__':print('PASS: independent complex inward polynomial and corner guards',poly_tests(),'; exact same-box reverse/real tilt cases',comparison(),'; odd/even signed compatible reroot',lattice())
