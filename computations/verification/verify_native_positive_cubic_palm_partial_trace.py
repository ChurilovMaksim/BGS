#!/usr/bin/env python3
"""Finite exact rational root-of-unity cube kernel, Gram decomposition and harmonic-mean checks.
Numerical arbitrary circle spectra complement the exact checks. No actual asymptotic mean.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from itertools import product
import random
import numpy as np
from math import pi


def trig(M):
    if M==4:return [F(1),F(0),F(-1),F(0)],[F(0),F(1),F(0),F(-1)],1
    if M==6:return [F(1),F(1,2),F(-1,2),F(-1),F(-1,2),F(1,2)],[F(0),F(1,2),F(1,2),F(0),F(-1,2),F(-1,2)],3
    raise ValueError('unsupported exact circle')

def kernels(M,q):
    c,s,d=trig(M)
    den=[1-2*q*x+q*q for x in c]
    return [(1-q*q)/x for x in den],[2*q*y/x for y,x in zip(s,den)],d

def tr(A):return sum(A[i][i] for i in range(len(A)))
def matmul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]

def main():
    rng=random.Random(301230); kernels_count=triangle=grams=harmonic=radial=0
    for M in (4,6):
        c,s,d=trig(M)
        for r in (F(1,7),F(1,3),F(1,2),F(3,4),F(8,9),F(19,20)):
            q=r*r;P,H,d=kernels(M,q);Pr,_,_=kernels(M,r)
            A=3*q/(1+q)**2;b=(1-q**3)/(1+q)**3
            K3={}
            for i,j,k in product(range(M),repeat=3):
                x,y,z=(i-j)%M,(j-k)%M,(k-i)%M
                exact=(P[x]*P[y]+P[y]*P[z]+P[z]*P[x]+d*(H[x]*H[y]+H[y]*H[z]+H[z]*H[x])-1)/2
                positive=q/(1+q)**2*(P[x]*P[y]+P[y]*P[z]+P[z]*P[x])+b*P[x]*P[y]*P[z]
                assert exact==positive and positive>0
                K3[i,j,k]=exact;kernels_count+=1
                # Independent exact harmonic mean lower and symmetry, all origin labels.
                Pi,Pj=Pr[(k+i)%M],Pr[(k+j)%M]
                assert P[(i-j)%M]>=(1+r*r)/2*Pi*Pj/(Pi+Pj);harmonic+=1
            for n in (3,5,7,9):
                for _ in range(10):
                    labels=[rng.randrange(M) for i in range(n)]
                    K=lambda Q:[[kernels(M,Q)[0][(i-j)%M]/n for j in labels] for i in labels]
                    L=K(q);L2=K(q*q);L3=K(q**3)
                    h=[sum(row) for row in L]; hs=sum(x*x for x in h)/n
                    cube=tr(matmul(matmul(L,L),L)); baseline=(1+q**3)/(1-q**3)
                    exact_c=sum(K3[i,j,k] for i,j,k in product(labels,repeat=3))/n**3
                    assert exact_c==A*hs+b*cube
                    assert hs-1<=exact_c-1<=64*(hs-1)
                    assert hs>=1 and cube>=baseline;triangle+=1
                    u=[]
                    for m in range(1,M+1):
                        re=sum(c[(m*x)%M] for x in labels)/n
                        im=sum(s[(m*x)%M] for x in labels)/n
                        u.append(re*re+d*im*im)
                    su=lambda z:sum(z**h*u[h-1] for h in range(1,M+1))/(1-z**M)
                    quadratic=2*((1+q+q**2+q**3)*su(q)-(q+q**2)*su(q*q))/(1-q**3)
                    direct_DR=tr(matmul(L,L2))-baseline
                    direct_GR=cube-2*tr(matmul(L,L2))+tr(L3)
                    assert quadratic==direct_DR and quadratic>=0 and direct_GR>=0
                    assert exact_c-1==A*(4*su(q)+sum((x-1)**2 for x in h)/n)+b*(2*quadratic+direct_GR)
                    assert tr(L3)==baseline;grams+=1
    # Arbitrary non-grid angles, including random close pairs, integrated directly.
    rg=np.random.default_rng(20261230)
    s=(np.arange(32768)+.125)*2*pi/32768
    for n in (5,13,31):
        for r in (.3,.7,.95,.99):
            for case in range(3):
                x=rg.uniform(-pi,pi,n)
                if case==1:x[:3]=x[0]+np.arange(3)*.00001
                if case==2:x[:]=x[0]+np.arange(n)*.001
                q=r*r;P=lambda t,R:(1-R*R)/(1+R*R-2*R*np.cos(t))
                K=P(x[:,None]-x[None,:],q)/n;h=K.sum(1);hs=np.mean(h*h)
                predicted=3*q/(1+q)**2*hs+(1-q**3)/(1+q)**3*np.trace(K@K@K)
                X=P(s[:,None]+x[None,:],r).mean(1);observed=np.mean(X**3)
                assert abs(observed-predicted)<=2e-8*(1+observed)
                assert hs<=observed+1e-8 and observed-1<=64*(hs-1)+1e-8
                radial+=1
    print(f"PASS: {kernels_count} exact positive triple kernels; {harmonic} exact harmonic-mean lower bounds; {triangle} exact cubic/Palm/triangle comparisons; {grams} exact positive Gram/frequency decomposition controls; {radial} independent numerical arbitrary-angle Poisson integrations.")
if __name__=='__main__':main()
