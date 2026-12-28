#!/usr/bin/env python3
"""Independent exact finite constituent guards for native joint-entry CDF.
Source SHA9d22b980... . No native moment or analytic asymptotic proof by replay.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from math import comb, factorial as f
from itertools import product
import random


def need(ok, what):
    if not ok: raise RuntimeError(what)


def add(a,b):
    out=[F(0)]*max(len(a),len(b))
    for i,x in enumerate(a): out[i]+=x
    for i,x in enumerate(b): out[i]+=x
    return out


def scale(a,c): return [c*x for x in a]


def mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return out


def facnorm(a): return sum(abs(x)*f(i) for i,x in enumerate(a))


def moment(a): return sum(x*f(i) for i,x in enumerate(a))


def laguerre(k): return [F((-1)**i*comb(k,i),f(i)) for i in range(k+1)]


def check_coeff():
    ls=[laguerre(k) for k in range(17)]
    cnt=0
    for i,j in product(range(17),repeat=2):
        p=mul(ls[i],ls[j])
        need(moment(p)==int(i==j),'orthonormality')
        need(facnorm(p)<=3**(i+j),'factorial product norm')
        need(facnorm([0]+p)<=(i+j+1)*3**(i+j),'weighted product norm')
        cnt+=3
    rng=random.Random(1805)
    for k in range(13):
        for trial in range(40):
            c=[F(rng.randrange(-7,8),rng.randrange(1,8)) for _ in range(k+1)]
            p=[F(0)]
            for i,ci in enumerate(c): p=add(p,scale(ls[i],ci))
            sq=mul(p,p); xsq=[F(0)]+sq
            need(moment(sq)==sum(ci*ci for ci in c),'square norm')
            need(moment(sq)<=(k+1)*moment(xsq),'Hardy')
            need(facnorm(sq)<=F(9**(k+1),8)*moment(sq),'square coefficient (12)')
            need(facnorm(xsq)<=F((2*k+1)*(k+1)*9**(k+1),8)*moment(xsq),'weighted coefficient (13)')
            need(facnorm(sq)<=100**(2*k)*moment(sq),'C_* even')
            need(facnorm(xsq)<=100**(2*k+1)*moment(xsq),'C_* odd')
            cnt+=6
    return cnt


def det(A):
    a=[[F(x) for x in row] for row in A]; n=len(a); d=F(1)
    for j in range(n):
        i=next((i for i in range(j,n) if a[i][j]),None)
        if i is None: return F(0)
        if i!=j: a[i],a[j]=a[j],a[i]; d=-d
        t=a[j][j]; d*=t
        for i in range(j+1,n):
            h=a[i][j]/t
            for k in range(j+1,n): a[i][k]-=h*a[j][k]
    return d


def check_density():
    cnt=0;rng=random.Random(15)
    for p in range(1,7):
        for q in range(1,7):
            for N in (2*(p+q),2*(p+q)+1,41):
                pref=F(1); pref2=F(1)
                for j in range(1,q+1):
                    # exact radial density normalization: pi powers canceled
                    m=N-p-j
                    integral=sum(F((-1)**k*comb(m,k),p+k) for k in range(m+1))/f(p-1)
                    gamma_ratio=f(N-j)//f(N-p-j)
                    need(integral*gamma_ratio==1,'conditional sphere integral')
                    pref*=F(gamma_ratio,N**p)
                    for i in range(1,p+1): pref2*=F(N-i-j+1,N)
                    cnt+=1
                need(pref==pref2,'scaled block prefactor');cnt+=1
                # exact telescoping determinant factor, using real rational
                # samples (an exact subset of complex upper blocks).
                for trial in range(4):
                    z=[[F(rng.randrange(-3,4),16*p*q) for _ in range(q)] for _ in range(p)]
                    D=[]
                    for j in range(q+1):
                        C=[[int(a==b)-sum(z[a][k]*z[b][k] for k in range(j)) for b in range(p)] for a in range(p)]
                        D.append(det(C)); need(D[-1]>0,'positive sample compression')
                    term=F(1)
                    for j in range(1,q+1):
                        term*=D[j-1]**(-1)*(D[j]/D[j-1])**(N-p-j)
                    need(term==D[-1]**(N-p-q),'conditional determinant telescoping');cnt+=1
                for lam in (0,1,F(N,4),F(N,2),F(3*N,4),N-1):
                    a0=p+q;c0=N-a0
                    need(F(a0)*lam/N-F(c0)*lam*lam/(2*N*N)<=F(a0*a0,2*c0),'density complete-square upper');cnt+=1
    # Exact power-series upper/lower partial sums for -log(1-v).
    for a in range(1,21):
        v=F(a,40)
        for K in range(3,10):
            partial=sum(v**k/k for k in range(1,K+1))
            tail=v**(K+1)/((K+1)*(1-v))
            # sharp elementary bounds used in (19),(22).
            need(partial>=v+v*v/2,'log lower partial')
            need(partial+tail<=v+v*v,'log upper residual');cnt+=2
    return cnt


def check_trunc():
    cnt=0
    # a lower shift cancels; for 0<=time<=upper, write exp(-time)=u,
    # exp(-upper)=v <=u, conditional survival=(u-v)/(1-v)<=u.
    for den in range(2,30):
        for b in range(den):
            v=F(b,den)
            for a in range(b,den+1):
                u=F(a,den)
                need(0<=(u-v)/(1-v)<=u,'truncated memoryless domination');cnt+=1
    for p,q in product(range(1,10),repeat=2):
        d=p*q;l=max(p,q)
        for t in (0,1,7,30,120):
            # (T_++Gamma(d)) second moment exactly.
            need(t*t+2*t*d+d*(d+1)<=2*(t+l*l)**2,'conditional W^2');cnt+=1
    return cnt


def prod(xs):
    v=F(1)
    for x in xs: v*=x
    return v


def check_brackets():
    cnt=0;rng=random.Random(1805)
    for k in range(1,16):
        for trial in range(100):
            I=[rng.randrange(2) for _ in range(k)]
            U=[i+F(rng.randrange(0,20),rng.randrange(1,10)) for i in I]
            G=[u-i+F(rng.randrange(0,20),rng.randrange(1,10)) for u,i in zip(U,I)]
            up=prod(U);cor=sum(G[j]*prod(U[:j]+U[j+1:]) for j in range(k))
            need(up-cor<=prod(I)<=up,'positive product pointwise')
            # separate expectation arithmetic, including tiny factors and zero p
            p=[F(rng.randrange(0,6),10**rng.randrange(1,5)) for _ in I]
            dd=[F(rng.randrange(0,8),10**rng.randrange(1,5)) for _ in I]
            u=[pj+dj*F(rng.randrange(0,10),10) for pj,dj in zip(p,dd)]
            g=[dj for dj in dd]
            pi=prod(p); uu=prod(u); gamma=sum(g[j]*prod(u[:j]+u[j+1:]) for j in range(k))
            need(0<=uu-pi<=gamma,'positive expectation telescope')
            need(gamma<=sum(dd)*prod(1+dj for dj in dd),'absolute product error')
            if pi:
                delta=[dj/pj for dj,pj in zip(dd,p)]
                need(gamma/pi<=sum(delta)*prod(1+dj for dj in delta),'relative product error')
            cnt+=3+int(pi>0)
    for K in range(1,200):
        for l in range(1,K+1):
            D=K//l
            need(l*D<=K and D>=F(K,2*l),'degree allocation');cnt+=1
    return cnt


def main():
    print('PASS exact factorial polynomial/Hardy controls:',check_coeff(),flush=True)
    print('PASS sphere normalization, Haar block determinant/prefactor, log ratio controls:',check_density(),flush=True)
    print('PASS truncated conditional energy controls:',check_trunc(),flush=True)
    print('PASS positive product telescope and degree controls:',check_brackets(),flush=True)
    print('Scope: exact finite constituent algebra; no native dynamics or full measure theorem certified.')

if __name__=='__main__': main()
