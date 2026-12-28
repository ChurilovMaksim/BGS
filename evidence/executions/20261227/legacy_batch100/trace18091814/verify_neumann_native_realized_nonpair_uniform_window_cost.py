#!/usr/bin/env python3
"""Finite constituent checks for exact shifted pair-window cost inequality.
Uses only integer signed permutation tensor models and exact rational weights.
No claim these toy clocks are the native law or establish its limit.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
from fractions import Fraction as F
import random


def need(ok, what):
    if not ok: raise RuntimeError(what)


def pm(A,B):
    # signed permutation sends input i -> signed output A[i]
    return tuple((A[B[i][0]][0],B[i][1]*A[B[i][0]][1]) for i in range(len(A)))


def pi(A):
    B=[None]*len(A)
    for i,(j,s) in enumerate(A):B[j]=(i,s)
    return tuple(B)


def power(A,k):
    B=tuple((i,1) for i in range(len(A)))
    for _ in range(abs(k)):B=pm(A if k>=0 else pi(A),B)
    return B


def apply(A,x):
    y=[0]*len(x)
    for i,(j,s) in enumerate(A): y[j]=s*x[i]
    return tuple(y)


def diff(x,y):return tuple(a-b for a,b in zip(x,y))


def scale(x,z):return tuple(z*a for a in x)


def ss(x):return sum(a*a for a in x)


def tensor(A,B):
    n=len(B)
    return tuple((j*n+b,s*t) for j,s in A for b,t in B)


def test_clock():
    rng=random.Random(1810);cnt=0
    for n,m in product(range(2,7),repeat=2):
        I=tuple((i,1) for i in range(n));J=tuple((j,1) for j in range(m))
        def randperm(k):
            v=list(range(k));rng.shuffle(v);return tuple((a,rng.choice((-1,1))) for a in v)
        QA=tensor(randperm(n),J); QC=tensor(I,randperm(m));R=tensor(randperm(n),J)
        Q=pm(QA,QC);need(Q==pm(QC,QA),'commuting pair clocks')
        for trial in range(8):
            x=tuple(rng.randrange(-7,8) for _ in range(n*m));z=rng.choice((-1,1))
            for k in range(1,6):
                QA_k=power(QA,k); QC_mk=power(QC,-k)
                qdiff=diff(apply(power(Q,k),x),scale(x,z**k))
                w=diff(apply(QA_k,x),scale(apply(QC_mk,x),z**k))
                need(w==apply(QC_mk,qdiff),'common telescope identity')
                need(ss(qdiff)<=k*k*ss(diff(apply(Q,x),scale(x,z))),'common telescope bound')
                for j in range(21):
                    Rj=pm(power(QA,-j),pm(R,power(QA,j)))
                    Rk=pm(power(QA,-k),pm(R,QA_k)); Rjk=pm(power(QA,-j-k),pm(R,power(QA,j+k)))
                    left=diff(apply(Rjk,x),apply(Rk,x))
                    right=apply(power(QA,-k),diff(apply(Rj,apply(QA_k,x)),apply(R,apply(QA_k,x))))
                    need(left==right,'exact shifted difference')
                    need(pm(Rj,QC)==pm(QC,Rj),'spectator commutation')
                    base=diff(apply(Rj,x),apply(R,x))
                    aux=diff(apply(Rj,scale(apply(QC_mk,x),z**k)),apply(R,scale(apply(QC_mk,x),z**k)))
                    need(ss(base)==ss(aux),'spectator error no j growth')
                    rem=diff(diff(apply(Rj,apply(QA_k,x)),apply(R,apply(QA_k,x))),aux)
                    need(rem==diff(apply(Rj,w),apply(R,w)) and ss(rem)<=4*ss(w),'pair difference norm<=2')
                    cnt+=4
    return cnt


def test_weights():
    # Exact sine-square tapers for J=1,2,3,5 (rational cos 2theta).
    weights={1:[F(1)],2:[F(1,2)]*2,3:[F(1,4),F(1,2),F(1,4)],
             5:[F(1,12),F(1,4),F(1,3),F(1,4),F(1,12)]}
    # Additional rational triangular normalized weight profiles exercise
    # the exact weight-shift bound independently of sin approximation.
    for J in range(4,80):
        if J in weights:continue
        t=[min(i+1,J-i) for i in range(J)]
        weights[J]=[F(x,sum(t)) for x in t]
    rng=random.Random(1813);cnt=0
    for J,w in weights.items():
        need(sum(w)==1 and max(w)<=F(2,J+1),'taper normalized/max')
        need(all(abs(a-b)<=F(44,7*(J+1)**2) for a,b in zip(w,w[1:])),'taper variation')
        for k in range(1,J):
            for _ in range(4):
                d=[F(rng.randrange(0,21),10) for _ in w]
                S=sum(a*b*b for a,b in zip(w,d))
                tail=sum(w[J-k:]);need(tail<=F(2*k,J+1),'tail mass')
                shift=sum(w[j]*d[j+k]**2 for j in range(J-k))
                err=4*sum(abs(w[i-k]-w[i]) for i in range(k,J))
                need(shift<=S+err,'shift weighted sum')
                L=min(d[j]+d[j+k] for j in range(J-k))
                need(2*S+err>=L*L*(1-tail)/2,'weighted scalar triangle lower')
                need(S>=L*L*(1-F(2*k,J+1))/4-F(88*k,7*(J+1)),'conservative pi bound')
                cnt+=4
    return cnt


def main():
    print('PASS exact signed permutation pair-clock identities:',test_clock())
    print('PASS exact taper/shift and scalar cost lower arithmetic:',test_weights())
    print('Scope: finite constituent inequalities only, not the native semiclassical limit.')

if __name__=='__main__':main()
