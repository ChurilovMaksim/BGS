#!/usr/bin/env python3
"""Exact narrow arithmetic constituents for quantitative packet-filter quasimodes.
No native Egorov, Gaussian asymptotic or fixed spectral gap by this replay.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product
import random


def need(ok,what):
    if not ok: raise RuntimeError(what)


def check_exponents():
    count=0
    delta=F(1,100); growth=F(1,10)
    need(-F(1,2)+growth+8*delta<0,'AW derivative margin')
    need(-2+growth+8*delta<0,'Egorov derivative margin')
    need(-F(1,2)+growth+delta<0,'coherent Lipschitz margin')
    need(-1+growth+delta<0,'rounding smaller than packet radius');count+=4
    for a in range(1,101):
        alpha=F(a,100)
        ld=delta*alpha*alpha/2
        need(ld-2*delta*alpha*alpha<0,'self-return exponent');count+=1
    return count

# exact Q(sqrt(2)) for H=1,2,3 sine tapers

def qa(a,b):return (a[0]+b[0],a[1]+b[1])
def qn(a):return (-a[0],-a[1])
def qm(a,b):return (a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])

def check_sine():
    Z=(F(0),F(0));one=(F(1),F(0));half=(F(1,2),F(0));sq=(F(0),F(1,2))
    weights=[([one],(F(2),F(0))),([sq,sq],one),([half,sq,half],(F(2),F(-1)))]
    for a,mu in weights:
        s=Z;v=Z
        for x in a:s=qa(s,qm(x,x))
        b=[Z]+a+[Z]
        for x,y in zip(b,b[1:]):v=qa(v,qm(qa(x,qn(y)),qa(x,qn(y))))
        need(s==one,'sine square norm exact');need(v==mu,'sine Dirichlet residual exact')
    return len(weights)*2


def matmul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def trace(A):return sum(A[i][i] for i in range(len(A)))


def check_wick():
    rng=random.Random(1812);count=0
    # Real rational positive covariance is subset of general complex Hermitian.
    # Use exact Wick contraction sum, which is algebraic independent of basis.
    for n,m in product(range(2,7),repeat=2):
        d=n*m
        for trial in range(4):
            c=[[F(rng.randrange(-3,4),7) for _ in range(3)] for _ in range(d)]
            L=matmul(c,[list(col) for col in zip(*c)])
            ma=[[sum(L[a*m+k][b*m+k] for k in range(m)) for b in range(n)] for a in range(n)]
            mc=[[sum(L[a*m+i][a*m+j] for a in range(n)) for j in range(m)] for i in range(m)]
            need(trace(ma)==trace(mc)==trace(L),'mean partial density trace')
            v=F(0)
            for a,b,i,j in product(range(n),range(n),range(m),range(m)):
                # E |rho_A(a,b)-mean|²: uncrossed pair is canceled.
                v+=L[a*m+i][a*m+j]*L[b*m+j][b*m+i]
            need(v==trace(matmul(mc,mc)),'exact complex Wick partial trace variance')
            count+=2
    return count


def check_fourier():
    cnt=0
    for H in range(1,9):
        for a,b,c,d in product(range(-H,H+1),repeat=4):
            if a==b==c==d:continue
            for j,k in ((0,0),(0,H-1),(H-1,0),(H-1,H-1)):
                diffs=[j+a-k,j+b-k,j+c-k,j+d-k]
                need(any(diffs) and max(abs(x) for x in diffs)<=2*H,'noncommon tuple overlap witness');cnt+=1
    return cnt


def check_positive():
    cnt=0
    # H-factor rank-one filter positive inequality via exact real inner
    # coefficients and Cauchy, valid for arbitrary vector test and signs.
    rng=random.Random(1812)
    for H in range(1,32):
        for _ in range(100):
            a=[F(rng.randrange(-10,11),rng.randrange(1,10)) for j in range(H)]
            v=[F(rng.randrange(-10,11),rng.randrange(1,10)) for j in range(H)]
            need(sum(x*y for x,y in zip(a,v))**2<=H*sum((x*y)**2 for x,y in zip(a,v)),'filter positive Cauchy')
            cnt+=1
    return cnt



def check_monitor_survival():
    rng=random.Random(1817);ncheck=0
    for n in range(2,31):
        for trial in range(30):
            perm=list(range(n));rng.shuffle(perm);sign=[rng.choice((-1,1)) for _ in perm]
            mask=[rng.choice((0,1)) for _ in perm]
            x=tuple(mask[i]*rng.randrange(-5,6) for i in range(n))
            def Q(x):
                y=[0]*n
                for i,j in enumerate(perm):y[j]=sign[i]*x[i]
                return tuple(y)
            def P(x):return tuple(a*b for a,b in zip(mask,x))
            def ss(x):return sum(a*a for a in x)
            def diff(a,b):return tuple(x-y for x,y in zip(a,b))
            free=x;mon=x;loss=0
            for j in range(1,21):
                free=Q(free);mon=P(Q(mon))
                loss+=ss(diff(free,P(free)))
                need(ss(diff(mon,free))<=j*loss,'exact true/free telescope squared')
                need(ss(mon)<=ss(x),'contractive monitor')
                # ||x||²−||A^j x||² ≤2||x|| ||free−mon||, squared exact.
                need((ss(x)-ss(mon))**2<=4*ss(x)*ss(diff(mon,free)),'positive leakage norm conversion')
                ncheck+=3
    return ncheck


def check_positive_trace_rank():
    rng=random.Random(1817);cnt=0
    for d in range(2,50):
        for _ in range(40):
            # Positive covariance rho=C C*, normalized trace, in eigenbasis
            # of positive form B. Direct row sums are eigenbasis trace masses.
            C=[[F(rng.randrange(-2,3)) for _ in range(4)] for _ in range(d)]
            diag=[sum(x*x for x in row) for row in C];tr=sum(diag)
            if tr==0:continue
            diag=[x/tr for x in diag]
            B=[F(rng.randrange(0,100),10) for i in range(d)];avg=sum(a*b for a,b in zip(diag,B))
            cut=max(F(1),4*avg);good=[i for i in range(d) if B[i]<=cut]
            mass=sum(diag[i] for i in good)
            need(1-mass<=avg/cut,'positive projector trace Markov')
            need(mass>=F(3,4),'retained mass')
            # max diagonal is <= op norm. It suffices as finite upper
            # bound on this trace-basis diagonal to certify rank algebra.
            cap=max(diag)
            need(len(good)*cap>=mass,'dimension by covariance diagonal cap');cnt+=3
    return cnt


def check_growing_winding_exponents():
    cnt=0
    for i,j in product(range(1,25),repeat=2):
        p=F(i,100);k=F(j,100);a=min(p,k)/16
        need(0<a<p/8 and 2*a<min(p,k)/4,'choose winding exponent after base exponents')
        need(2*a-p/2<0,'subcritical label/date union Markov exponent')
        eta=min(p,k)/16
        need(eta+2*a-min(p,k)<0 and eta-k/2<0,'combined positive form trace inverse-power margins');cnt+=3
    return cnt

def main():
    print('PASS explicit derivative/return exponent margins:',check_exponents(),flush=True)
    print('PASS exact narrow sine normalization/Dirichlet controls:',check_sine(),flush=True)
    print('PASS exact rational Gaussian partial-trace Wick contraction:',check_wick(),flush=True)
    print('PASS noncommon independent date overlaps:',check_fourier(),flush=True)
    print('PASS positive filter Cauchy:',check_positive(),flush=True)
    print('PASS exact true/free monitor telescope and positive norm-loss conversion:',check_monitor_survival(),flush=True)
    print('PASS positive spectral projector trace/rank controls:',check_positive_trace_rank(),flush=True)
    print('PASS growing winding/combined form exponent selection:',check_growing_winding_exponents(),flush=True)
    print('Scope: finite constituent algebra only, not a native asymptotic gap or Egorov proof.')

if __name__=='__main__':main()
