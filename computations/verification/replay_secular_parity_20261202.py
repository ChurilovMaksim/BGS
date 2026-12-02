#!/usr/bin/env python3
"""Finite exact secular-parity, Walsh reconstruction and signature checks only."""
from fractions import Fraction as F
from itertools import product, combinations


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def inertia(A):
    A=[list(row) for row in A]; pos=neg=0
    while A:
        n=len(A); i=next((i for i in range(n) if A[i][i]),None)
        if i is not None:
            h=A[i][i]; pos+=h>0; neg+=h<0; ix=[j for j in range(n) if j!=i]
            A=[[A[j][k]-A[j][i]*A[i][k]/h for k in ix] for j in ix]; continue
        jk=next(((j,k) for k in range(n) for j in range(k) if A[j][k]),None)
        if jk is None: return pos,neg,n
        i,j=jk; h=A[i][j]; pos+=1; neg+=1; ix=[k for k in range(n) if k not in jk]
        A=[[A[a][b]-(A[a][i]*A[j][b]+A[a][j]*A[i][b])/h for b in ix] for a in ix]
    return pos,neg,0


def toeplitz_checks():
    # Reciprocal-conjugate multiset: ±1 and a circle conjugate pair;
    # (2,1/2), and the quadruple ±2i,±i/2 off the circle.
    checked=0
    for a,b,c,d,e in product(range(3),range(2),range(3),range(3),range(2)):
        N=a+b+2*c+2*d+4*e
        if not N: continue
        trace=[]; v=(F(1),F(0)); circ=(F(3,5),F(4,5))
        for k in range(N):
            v0,vi=v
            trace.append(F(a+b*(-1)**k+2*c*v0)+d*(F(2)**k+F(2)**(-k))+
                         (2*e*(F(2)**k+F(2)**(-k))*(-1)**(k//2) if k%2==0 else 0))
            v=(v0*circ[0]-vi*circ[1],v0*circ[1]+vi*circ[0])
        H=[[trace[abs(j-k)] for k in range(N)] for j in range(N)]
        p,n,z=inertia(H)
        circle=(a>0)+(b>0)+2*(c>0); pairs=(d>0)+2*(e>0)
        require((p,n,z)==(circle+pairs,pairs,N-circle-2*pairs),'inertia')
        checked+=1
    return checked


def parity_and_walsh():
    # Projective chart: real zeros lift to a real secular sign; off-real
    # conjugate pairs contribute positive factors on the chart.
    ys=[F(i,3) for i in range(-4,5)]; ends=[F(i,5) for i in range(-13,14) if F(i,5) not in ys]
    tested=0
    for u,v in product(range(4),repeat=2):
        copies=[(y,(k+u+v*k)%4) for k,y in enumerate(ys)]; signs={}
        for t in ends:
            value=(t*t+1)**(1+v)
            for y,m in copies: value*=(t-y)**m
            signs[t]=1 if value>0 else -1
        for x,y in combinations(ends,2):
            nn=sum(m for z,m in copies if x<z<y)
            require(signs[x]*signs[y]==(-1)**nn,'count parity'); tested+=1
    # Bit-vector laws generated exactly by all offsets of various discrete
    # spectra and all character expectations (distribution-independent).
    inversions=0
    for n in range(7,26):
        words=[sum(sum(((j*j+o+2*k)%n in {0,1,3}) for j in range(k+2))%2<<k
                   for k in range(4)) for o in range(n)]
        chars=[sum((-1)**((w&a).bit_count()) for w in words) for a in range(16)]
        for b in range(16):
            require(sum((-1)**((b&a).bit_count())*chars[a] for a in range(16))==16*words.count(b),'Walsh'); inversions+=1
    return tested,inversions


if __name__=='__main__':
    N=toeplitz_checks(); P,W=parity_and_walsh()
    print(f'PASS: {N} exact Toeplitz inertia cases (incl. nullity), {P} parity checks, {W} Walsh inversions.')
