"""Finite exact arithmetic replay of the sparse split-hyperbola echo lemma.
No efficacy or physical asymptotic is inferred from this replay.
"""
from collections import Counter
from math import ceil


def req(ok):
    if not ok:
        raise ArithmeticError('split orbit echo check failed')


def val7(n):
    req(n>0)
    z=0
    while n%7==0:
        n//=7
        z+=1
    return z


def root(n):
    d,M=3,7
    for _ in range(1,n):
        d=next(x for x in range(d,d+7*M,M) if (x*x-2)%(7*M)==0)
        M*=7
    return d


def chart(a,b,d,N):
    return (a+d*b)%N, ((d*b-a)*pow(2*d,-1,N))%N


def omega(v,w,N):
    return (v[0]*w[1]-v[1]*w[0])%N


def hist_echo(n):
    N=7**n
    d=root(n)
    u=3+2*d
    T=3*N//7
    # Positive arbitrary weighted Weyl dictionary: identity removed.
    labels={(1,3):11,(3,1):13,(0,3):5,(2,6):7,(6,3):9}
    if n>1:
        labels.update({(7,14):17,(1,10):19,(3,8):23})
    v=(0,1)
    x,y=chart(*v,d,N)
    req(x%7!=0 and y%7!=0)
    h1=Counter()
    h2=Counter()
    count=0
    for j in range(T):
        req(chart(*v,d,N)==(x*pow(u,j,N)%N,y*pow(u,-j,N)%N))
        phases=Counter()
        for w,p in labels.items():
            phases[omega(v,w,N)]+=p
        for a,p in phases.items():
            for b,q in phases.items():
                h1[(a-b)%N]+=p*q
        for w,p in labels.items():
            for w2,q in labels.items():
                t=((w[0]-w2[0])%N,(w[1]-w2[1])%N)
                tx,ty=chart(*t,d,N)
                phi=(x*ty*pow(u,j,N)-y*tx*pow(u,-j,N))%N
                req(phi==omega(v,t,N))
                h2[phi]+=p*q
                count+=1
        v=((3*v[0]+4*v[1])%N,(2*v[0]+3*v[1])%N)
    req(v==(0,1) and h1==h2)
    return count


def stationary(n):
    N=7**n
    d=root(n)
    u=3+2*d
    orbit={pow(u,j,N) for j in range(3*N//7)}
    req(orbit=={x for x in range(N) if x%7 in (1,2,4)})
    M=7**((n+1)//2)
    L=N//M
    count=0
    for a,b in [(1,0),(0,1),(3,4),(1,1),(5,5),(10,9),(7,1),(1,7)]:
        roots=set()
        for x in orbit:
            x0=x%M
            phase=(a*x+b*pow(x,-1,N))%N
            affine=(a*x0+b*pow(x0,-1,N)+(x-x0)*(a-b*pow(x0,-2,N)))%N
            req(phase==affine)
            if (a*x0*x0-b)%L==0:
                roots.add(x0)
            count+=1
        req(len(roots)<=2*(M//L))
        if a*b%7==0:
            req(not roots)
    return count


def lower(n):
    N=7**n
    d=root(n)
    u=3+2*d
    count=0
    for r in range(1,n):
        D=3*7**(r-1)
        for i in [1,2,3,7,9,14,49,343,2401]:
            for sign in (-1,1):
                y=(pow(u,sign*D*i,N)-1)%N
                req((val7(y) if y else n)==min(r+val7(i),n))
                count+=1
    for shifts in ((3,), (3,21),(3,21,147),(6,3,42,21)):
        rho=sum(val7(i) for i in shifts)+len(shifts)
        for a,b in [(1,0),(0,1),(2,6),(7,1),(1,7)]:
            aa,bb=a,b
            for i in shifts:
                aa=aa*(pow(u,i,N)-1)%N
                bb=bb*(pow(u,-i,N)-1)%N
            req(min([val7(v) if v else n for v in (aa,bb)])==min(n,rho))
            for j in (-9,0,1,7,50):
                def df(k,t):
                    if k==0:
                        return (a*pow(u,t,N)+b*pow(u,-t,N))%N
                    return (df(k-1,t+shifts[k-1])-df(k-1,t))%N
                req(df(len(shifts),j)==(aa*pow(u,j,N)+bb*pow(u,-j,N))%N)
                count+=1
    return count


def exponents():
    count=0
    for L in range(100,1001,23):
        for s in range(L//2+1, 15*L,7):
            q=(s+L-1)//L
            if 2*q*(q+1)>L:
                continue
            r=s//(q+1)
            R=L//(4*(q+1))
            req(4*(r+1)>=L and (q+1)*r<=q*L)
            req(r>0 and R>0 and r+R<=L)
            req(r<=s-q*r<=r+q and 2*(q+1)*(L-r-q)>=L)
            count+=1
    return count


if __name__=='__main__':
    e=sum(hist_echo(n) for n in range(1,5))
    s=sum(stationary(n) for n in range(2,7))
    d=sum(lower(n) for n in range(2,23))
    q=exponents()
    print('PASS: exact echo pairs, stationary lifts, difference tests, truncation ranges:',e,s,d,q)
